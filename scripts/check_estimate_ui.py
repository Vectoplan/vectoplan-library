"""Optional browser regression. Use VP_WEB_PYTHON for a separate Playwright installation."""
import os
import subprocess
import sys
import tempfile
from check_estimates import env,tools

BROWSER = r"""
import os
from playwright.sync_api import sync_playwright
with sync_playwright() as pw:
    browser=pw.chromium.launch(headless=True)
    page=browser.new_page(viewport={"width":1500,"height":920},locale="de-DE")
    page.set_default_timeout(12000)
    errors=[]
    page.on("pageerror",lambda e:errors.append(str(e)))
    page.on("response", lambda r: print("HTTP", r.status, r.url.split("?")[0]) if r.status>=400 else None)
    page.goto(os.environ["LV_ENDPOINT"]+"/lv?project_public_id=prj_model#model_access="+os.environ["TEST_MODEL_GRANT"],wait_until="domcontentloaded")
    page.locator('#lv-setup-panel select[name=template] option[value=hochbau-neubau]').wait_for(state="attached")
    page.locator('#lv-setup-panel select[name=template]').select_option('hochbau-neubau')
    page.locator('#lv-setup-panel input[name=model]').uncheck()
    page.locator('#lv-setup-panel select[name=prices]').select_option('historic')
    page.locator('#lv-setup-panel button[name=submitSetup]').click()
    wall=page.locator('tr[data-item-id]').filter(has_text="Planziegel").first
    try:
        wall.wait_for()
        wall.dblclick()

        page.get_by_text("Library-Ansätze",exact=True).click()
        page.locator("#vp-estimates h3").wait_for()

        page.get_by_text("Offene Musterpositionen prüfen",exact=True).click()
        page.get_by_text("113 Kalkulationen ergänzen",exact=True).wait_for()
        assert "116,88" in page.locator("#vp-estimates section").inner_text()
        page.once("dialog",lambda dlg:dlg.accept())
        page.get_by_text("113 Kalkulationen ergänzen",exact=True).click()
        page.get_by_text("Kalkuliert 155,0789",exact=False).first.wait_for()
        assert "116,88" in page.locator("#price-calculation").inner_text()
        page.screenshot(path=os.path.join(os.environ['VP_SHOTS'],'vp-estimate-lv.png'))
        print("Alle 113 Altpositionen im Browser ergänzt",flush=True)
        page.get_by_text("Library-Ansätze",exact=True).click()
        page.locator("#vp-estimates h3").wait_for()
        page.locator("#vp-estimates input[type=search]").fill("Dryfix")
        page.locator("#vp-estimates select").select_option("wall-schlagmann_s9_dryfix_365")
        assert "172,123" in page.locator("#vp-estimates section").inner_text()
        assert "V.Plus" not in page.locator("#vp-estimates section h3").inner_text()
        page.locator("#vp-estimates table summary").first.click()
        page.screenshot(path=os.path.join(os.environ['VP_SHOTS'],'vp-estimate-screen.png'))
        assert page.locator("#vp-estimates").evaluate("e => e.scrollWidth <= e.clientWidth+1")
        page.locator("#vp-estimates input[aria-label^='Satz']").first.fill("49,5")
        page.locator("#vp-estimates input[placeholder^='Beleg']").fill("Teststundensatz")
        page.once("dialog",lambda dlg:dlg.accept())
        page.get_by_text("Im Firmenpreisbuch speichern",exact=True).click()
        page.get_by_text("Schätzung · Preisbuch V1",exact=False).wait_for()
        assert "170,748" in page.locator("#vp-estimates section").inner_text()
        page.get_by_text("Früheren Preisstand vergleichen",exact=True).click()
        page.get_by_text("Vergleichen",exact=True).click()
        page.once("dialog",lambda dlg:dlg.accept())
        page.get_by_text("V0 als neue Revision sichern",exact=True).click()
        page.get_by_text("Schätzung · Preisbuch V2",exact=False).wait_for()
        assert "172,123" in page.locator("#vp-estimates section").inner_text()
        assert not errors,errors
        print("UI OK · Preis wiederhergestellt",flush=True)
    except Exception as e:
        print("ERROR",str(e)[:450],page.locator("body").inner_text()[:620],flush=True)
        page.screenshot(path=os.path.join(os.environ['VP_SHOTS'],'vp-estimate-error.png'))
        raise
    finally:
        browser.close()
"""


def main():
    with tools["run"]("app",tools["GRANT"],env=env) as p:
        out,_=p.communicate(timeout=60)
        assert p.returncode==0
        env["TEST_MODEL_GRANT"]=out.strip().splitlines()[-1]
    with tools["serve"]("library",tools["LIBRARY"],env) as endpoint:
        env["VECTOPLAN_LIBRARY_INTERNAL_URL"]=endpoint
        env["VECTOPLAN_APP_CORE_SERVICE_API_KEY"]="test-model"
        with tools["serve"]("core",tools["CORE"],env) as core:
            env["VECTOPLAN_CORE_INTERNAL_URL"]=core
            lv_code=tools["LV"].split("c=app.test_client()")[0]
            with tools["serve"]("lv",lv_code,env) as lv:
                env["LV_ENDPOINT"]=lv
                env.setdefault("VP_SHOTS",tempfile.mkdtemp(prefix="vp-ui-"))
                subprocess.run([os.environ.get("VP_WEB_PYTHON",sys.executable),"-X","utf8","-B","-c",BROWSER],
                               env=env,check=True,timeout=100)
                print(env["VP_SHOTS"])


if __name__=="__main__":
    main()
