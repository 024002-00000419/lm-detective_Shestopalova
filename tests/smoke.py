"""Browser smoke test; requires playwright and Chromium. Run from repository root."""
from pathlib import Path
from playwright.sync_api import sync_playwright
import os, json
root = Path(__file__).resolve().parents[1]
screens = Path(os.environ.get("MINDCRIME_SCREENSHOTS", root / "docs" / "screenshots"))
screens.mkdir(parents=True, exist_ok=True)
with sync_playwright() as p:
    browser = p.chromium.launch(executable_path=os.environ.get("CHROMIUM_PATH","/usr/bin/chromium"), args=["--no-sandbox"])
    page = browser.new_page(viewport={"width":1440,"height":1000}, device_scale_factor=1)
    errors=[]
    page.on("pageerror", lambda error: errors.append(str(error)))
    page.goto((root/"index.html").as_uri())
    page.wait_for_selector(".hero")
    page.screenshot(path=str(screens/"01-overview.png"))
    page.locator('[data-page="evidence"]').click()
    page.wait_for_selector(".evidence-grid")
    page.screenshot(path=str(screens/"02-evidence.png"))
    for i in range(1,9):
        page.locator(f'[data-evidence="e{i}"]').click()
        assert page.locator("#modal").is_visible()
        if i==3:
            page.screenshot(path=str(screens/"03-evidence-detail.png"))
            page.locator('[data-note="e3"]').click()
        page.locator("#modal-close").click()
    assert page.locator("#evidence-count").inner_text()=="8/8"
    page.locator('[data-page="suspects"]').click()
    page.wait_for_selector(".suspect-grid")
    page.screenshot(path=str(screens/"04-suspects.png"))
    for person in ["vera","artem","nina","pavel"]:
        page.locator(f'[data-person="{person}"]').click()
        for i in range(3):
            page.locator(f'[data-question="{person}:{i}"]').click()
            assert page.locator(f'[data-question="{person}:{i}"]').get_attribute("aria-expanded")=="true"
    page.locator('[data-page="timeline"]').click()
    page.wait_for_selector(".timeline")
    page.screenshot(path=str(screens/"05-timeline.png"))
    page.locator('[data-page="notes"]').click()
    page.wait_for_selector("#notes-input")
    assert "Журнал служебных перемещений" in page.locator("#notes-input").input_value()
    page.locator("#notes-input").fill("Проверка сохранения заметок")
    page.reload()
    assert page.locator("#notes-input").input_value()=="Проверка сохранения заметок"
    page.locator('[data-page="verdict"]').click()
    page.wait_for_selector("#submit-verdict")
    page.locator("#submit-verdict").click()
    assert "Версия не завершена" in page.locator("#result").inner_text()
    page.locator("#suspect-select").select_option("vera")
    page.locator("#motive-select").select_option("catalog")
    for e in ["e3","e5","e7"]: page.locator(f'[data-select-evidence="{e}"]').check()
    page.locator("#submit-verdict").click()
    assert "Версия не доказана" in page.locator("#result").inner_text()
    page.locator("#suspect-select").select_option("artem")
    page.locator("#submit-verdict").click()
    assert "Дело раскрыто" in page.locator("#result").inner_text()
    assert page.locator("#progress-value").inner_text()=="100%"
    page.screenshot(path=str(screens/"06-verdict.png"))
    page.reload()
    assert "Дело раскрыто" in page.locator("#result").inner_text()
    page.on("dialog",lambda d:d.accept())
    page.locator("#reset").click()
    page.wait_for_selector(".hero")
    assert page.locator("#evidence-count").inner_text()=="0/8"
    assert not errors, errors
    mobile=browser.new_page(viewport={"width":390,"height":844},is_mobile=True,has_touch=True)
    mobile.goto((root/"index.html").as_uri())
    mobile.wait_for_selector(".hero")
    assert mobile.evaluate("document.documentElement.scrollWidth <= window.innerWidth")
    mobile.screenshot(path=str(screens/"07-mobile.png"),full_page=True)
    mobile.locator('[data-page="evidence"]').click()
    mobile.wait_for_selector(".evidence-grid")
    assert mobile.evaluate("document.documentElement.scrollWidth <= window.innerWidth")
    browser.close()
print("PASS: navigation, 8 clues, 12 responses, notes, reload, invalid/valid verdict, progress, reset, mobile; no page errors.")
