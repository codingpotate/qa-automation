from __future__ import annotations
import pytest
import pathlib

def attach_artifacts_on_failure(request, driver):
    failed = request.node.rep_call.failed if hasattr(request.node, 'rep_call') else False
    if failed:
        artifacts_dir = pathlib.Path("reports") / "artifacts"
        artifacts_dir.mkdir(parents=True, exist_ok=True)
        # Screenshot
        png_path = artifacts_dir / f"{request.node.name}.png"
        driver.save_screenshot(str(png_path))
        # HTML source
        html_path = artifacts_dir / f"{request.node.name}.html"
        with open(html_path, "w", encoding="utf-8") as f:
            f.write(driver.page_source)
        # Attach to Allure if available
        try:
            import allure  # type: ignore
            with open(png_path, "rb") as f:
                allure.attach(f.read(), name=f"{request.node.name}-screenshot", attachment_type=allure.attachment_type.PNG)
            with open(html_path, "r", encoding="utf-8") as f:
                allure.attach(f.read(), name=f"{request.node.name}-source", attachment_type=allure.attachment_type.HTML)
        except Exception:
            pass
