import contextlib
import io
import json
import re
import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.dont_write_bytecode = True
sys.path.insert(0, str(ROOT / "scripts"))
import kui  # noqa: E402
from kuilib import check, color as C, designmd, engine, preview, render, text as T, yamlmini  # noqa: E402


def run(*args):
    out, err = io.StringIO(), io.StringIO()
    with contextlib.redirect_stdout(out), contextlib.redirect_stderr(err):
        code = kui.main(list(args))
    return code, out.getvalue(), err.getvalue()


class Data(unittest.TestCase):
    def test_every_product_has_korean_words(self):
        self.assertEqual(set(T.products()), set(engine.product_names()))
        self.assertTrue(all(p["strong"] + p["weak"] for p in T.products().values()))

    def test_first_korean_word_finds_its_product(self):
        missed = [(n, w) for n, p in T.products().items() for w in (p["strong"] + p["weak"])[:1]
                  if engine.resolve_product(w + " 앱")["name"] != n]
        self.assertEqual(missed, [])

    def test_screens_are_complete(self):
        for s in T.screens():
            for key in ("regions", "components", "states", "do_ko", "dont_ko", "do_en", "dont_en", "aliases"):
                self.assertTrue(s[key], f"{s['id']}.{key}")
            self.assertIn(s["shell"], render.SHELLS)

    def test_fonts_support_hangul(self):
        google = {r["Family"]: r for r in engine.rows("google-fonts.csv")}
        for f in designmd.ko_fonts():
            for family in (f["heading"], f["body"]):
                self.assertTrue(family in designmd.CDN or "korean" in google[family]["Subsets"].lower(), family)


class Understanding(unittest.TestCase):
    CASES = {
        "병원 예약 앱": ("Medical Clinic", ["booking"]),
        "미용실 예약": ("Beauty/Spa/Wellness Service", ["booking"]),
        "공장 설비 모니터링 대시보드": ("Analytics Dashboard", ["monitoring", "dashboard"]),
        "여성 데이팅 앱 채팅 화면": ("Dating App", ["chat"]),
        "쇼핑몰 장바구니": ("E-commerce", ["cart"]),
    }

    def test_requests(self):
        for request, (product, screens) in self.CASES.items():
            d = designmd.build(request)
            self.assertEqual((d["product"]["name"], [s["id"] for s in d["screens"]]), (product, screens), request)

    def test_mood_beats_the_product_default(self):
        for request, style, dark in (("로그인 화면 깔끔하게", "minimalism-and-swiss-style", False),
                                     ("게임 커뮤니티 네온 느낌", "cyberpunk-ui", True),
                                     ("영어 단어 외우는 앱 귀엽게", "claymorphism", False),
                                     ("브루탈리즘 포트폴리오", "brutalism", False),
                                     ("minimal portfolio for a photographer", "minimalism-and-swiss-style", False)):
            d = designmd.build(request)
            self.assertEqual((d["raw"]["style"]["id"], d["dark"]), (style, dark), request)

    def test_every_mood_points_to_a_real_style(self):
        for _, style in designmd.MOODS:
            self.assertTrue(engine.style_row(style), style)
            self.assertNotEqual(engine.style_row(style)["Status"], "deprecated", style)

    def test_kiosk_overrules_a_low_contrast_mood(self):
        d = designmd.build("키오스크 뉴모피즘")
        self.assertEqual((d["raw"]["style"]["id"], d["swapped"]), ("accessible-and-ethical", "Neumorphism"))

    def test_office_systems_are_not_landing_pages(self):
        for request in ("사내 휴가 신청 시스템", "불량 검사 이미지 뷰어 프로그램", "정부 지원금 신청 폼", "internal asset system"):
            self.assertNotIn("landing", [s["id"] for s in designmd.build(request)["screens"]], request)

    def test_words_belong_to_one_product_and_one_screen(self):
        words = [w for p in T.products().values() for w in p["strong"] + p["weak"]]
        aliases = [a for s in T.screens() for a in s["aliases"]]
        self.assertEqual((len(words), len(aliases)), (len(set(words)), len(set(aliases))))

    def test_short_words_do_not_match_inside_others(self):
        self.assertNotIn("Beauty/Spa/Wellness Service", [h[1] for h in T.match_products("스파게티 레시피")])
        self.assertEqual(T.match_products("카펫"), [])

    def test_kiosk_alone_gets_a_whole_flow(self):
        d = designmd.build("키오스크 건강검진")
        self.assertEqual(d["device"], "kiosk")
        self.assertGreater(len(d["screens"]), 2)

    def test_unknown_request_admits_it(self):
        d = designmd.build("뷁뷁이")
        self.assertFalse(d["product"]["sure"])
        self.assertIn("뷁뷁이", d["unknown"])

    def test_english(self):
        d = designmd.build("industrial inspection dashboard")
        self.assertEqual((d["product"]["name"], d["korean"]), ("Analytics Dashboard", False))
        self.assertFalse(engine.is_display_font(designmd.build("dating app for women")["fonts"]["body"]))


class EveryProduct:
    """All 194 product types, split in four so the parts can run side by side."""
    part = 0

    def test_products_pass_their_own_check(self):
        bad = []
        for name in engine.product_names()[self.part::4]:
            for request, device in (("화면", None), ("screen", "kiosk")):
                d = designmd.build(request, product=name, device=device)
                bad += [(name, p["message"]) for p in check.review(render.design_md(d))]
                for mode in (d["light"], d["night"]):
                    for bg in ("primary", "primary-hover", "primary-pressed", "secondary", "accent", "success", "warning", "error", "info"):
                        fg = "on-primary" if bg.startswith("primary") else "on-" + bg
                        if C.contrast(mode[bg], mode[fg]) < 4.5:
                            bad.append((name, bg, mode[bg], mode[fg]))
        self.assertEqual(bad, [])


class Products0(EveryProduct, unittest.TestCase):
    part = 0


class Products1(EveryProduct, unittest.TestCase):
    part = 1


class Products2(EveryProduct, unittest.TestCase):
    part = 2


class Products3(EveryProduct, unittest.TestCase):
    part = 3


class Looks(unittest.TestCase):
    """A design must say what it looks like, not only that it is accessible."""

    def test_every_product_has_a_complete_look(self):
        from kuilib import looks
        ids = [x["id"] for x in looks.looks()]
        self.assertEqual(len(ids), len(set(ids)))
        for x in looks.looks():
            for key in ("tone", "signature", "imagery", "avoid"):
                self.assertEqual(len(x[key]), 2, x["id"])
            self.assertIn(x["fill"], ("filled", "lined"))
        used = {looks.pick(name, "")["id"] for name in engine.product_names()}
        self.assertEqual(used, set(ids))

    def test_requests_get_the_expected_look(self):
        for request, look in (("동네 소아과 진료 예약 모바일 화면", "picture-book"), ("설비 모니터링 대시보드", "control-room"),
                              ("동네 카페 홈페이지", "warm-shop"), ("구청 민원 키오스크", "clear-service"),
                              ("데이팅 앱", "festival"), ("kids learning app", "picture-book")):
            self.assertEqual(designmd.build(request)["direction"]["id"], look, request)

    def test_look_can_be_chosen(self):
        self.assertEqual(designmd.build("병원 예약", feel="quiet-luxury")["radius"], 0)
        with self.assertRaises(ValueError):
            designmd.build("병원 예약", feel="nope")

    def test_rule_only_styles_do_not_set_the_appearance(self):
        d = designmd.build("동네 소아과 진료 예약 모바일 화면", primary="#1F7A4D")
        self.assertEqual((d["raw"]["style"]["id"], d["filled"], d["radius"]), ("accessible-and-ethical", True, 20))
        text = render.design_md(d)
        self.assertIn("기억에 남을 한 가지", text)
        self.assertIn("바탕 규칙", text)

    def test_a_named_style_still_decides(self):
        self.assertFalse(designmd.build("네온 느낌 사이버펑크 게임 홈페이지")["plain"])


class Output(unittest.TestCase):
    def test_every_screen_previews_in_both_languages(self):
        ids = [s["id"] for s in T.screens()]
        for lang in ("ko", "en"):
            for device in ("web", "kiosk"):
                page = preview.html(designmd.build("x", screens=ids, lang=lang, device=device))
                self.assertEqual(page.count('<section class="block">'), len(ids) + 2)
                self.assertNotIn("VAR_", page)
                if lang == "en":
                    self.assertIsNone(T.HANGUL.search(page))

    def test_css_defines_every_variable_it_uses(self):
        page = preview.html(designmd.build("쇼핑몰", screens=[s["id"] for s in T.screens()]))
        used = set(re.findall(r"var\((--[\w-]+)\)", page))
        self.assertEqual(used - set(re.findall(r"(--[\w-]+)\s*:", page)), set())

    def test_brand_colour_is_kept(self):
        for value in ("#FFE100", "#0F766E", "#111111"):
            d = designmd.build("카페 앱", primary=value)
            self.assertEqual(d["light"]["primary"], value)
            self.assertGreaterEqual(C.contrast(d["light"]["primary"], d["light"]["on-primary"]), 4.5)
            self.assertGreaterEqual(C.contrast(d["light"]["link"], d["light"]["background"]), 4.5)

    def test_quotes_in_request_do_not_break_the_file(self):
        doc = render.design_md(designmd.build('카페 "봄날" <script>alert(1)</script> \\ 앱\n둘째 줄'))
        self.assertEqual([p for p in check.review(doc) if p["level"] == "error"], [])
        page = preview.html(designmd.build('카페 <script>alert(1)</script>'))
        self.assertNotIn("<script>alert", page)


class Commands(unittest.TestCase):
    def test_design_never_overwrites_silently(self):
        with tempfile.TemporaryDirectory() as tmp:
            (Path(tmp) / "DESIGN.md").write_text("mine", encoding="utf-8")
            self.assertEqual(run("design", "카페", "--out", tmp)[0], 3)
            self.assertEqual((Path(tmp) / "DESIGN.md").read_text(encoding="utf-8"), "mine")
            self.assertFalse((Path(tmp) / "design").exists())
            self.assertEqual(run("design", "카페", "--out", tmp, "--force")[0], 0)
            self.assertEqual(run("check", str(Path(tmp) / "DESIGN.md"))[0], 0)

    def test_json_and_errors(self):
        self.assertEqual(json.loads(run("design", "병원 예약 앱", "--json")[1])["product"], "Medical Clinic")
        self.assertEqual(run("design", "카페", "--screen", "nope")[0], 1)
        self.assertEqual(run("design", "카페", "--primary", "red")[0], 1)
        self.assertEqual(run("check", "missing.md")[0], 1)

    def test_find(self):
        code, out, _ = run("find", "한글 입력 폼 오류 메시지", "--domain", "ux")
        self.assertEqual(code, 0)
        self.assertIn("IME", out)
        self.assertEqual(run("find", "목록 성능", "--stack", "react")[0], 0)
        self.assertEqual(run("find", "뷁뷁이")[0], 2)
        code, out, _ = run("find", "예약 날짜 시간 선택", "--domain", "ux")
        self.assertEqual(code, 2)
        self.assertIn("screen booking", out)
        self.assertIn("Back Button", run("find", "뒤로 가기", "--domain", "ux")[1])

    def test_check_finds_planted_faults(self):
        doc = render.design_md(designmd.build("카페"))
        doc = doc.replace("{colors.on-primary}", "{colors.nope}", 1).replace("keep-all", "normal")
        rules = {p["rule"] for p in check.review(doc)}
        self.assertLessEqual({"broken-ref", "korean"}, rules)
        faint = "---\ncolors:\n  primary: \"#FFFFFF\"\n  x: \"#EEEEEE\"\ncomponents:\n  a:\n    backgroundColor: \"{colors.primary}\"\n    textColor: \"{colors.x}\"\n---\n"
        self.assertIn("contrast", {p["rule"] for p in check.review(faint)})


if __name__ == "__main__":
    unittest.main()
