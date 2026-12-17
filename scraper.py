
import pandas as pd
from playwright.sync_api import sync_playwright

with sync_playwright() as p:
    browser = p.chromium.launch(headless=True)
    page = browser.new_page()
    page.goto("https://gunbound.gg/en/ranking/")
    page.wait_for_selector("table tbody tr")

    filas = page.locator("table tbody tr")
    datos = []

    for i in range(50):
        celdas = filas.nth(i).locator("td")
        datos.append({
            "Posicion": celdas.nth(0).inner_text().strip(),
            "Name": celdas.nth(1).inner_text().strip(),
            "GP": int(celdas.nth(2).inner_text().strip().replace(",", ""))
        })

    browser.close()

df = pd.DataFrame(datos)
df.to_csv("ranking_gunbound.csv", index=False, encoding="utf-8-sig")
print(df.head())
print("CSV guardado correctamente.")
