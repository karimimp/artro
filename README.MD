
# How to Run Calculators on Windows

This guide explains how to start the app on a Windows computer. You only need to do the **First-Time Setup** steps once.

---

## Before You Start

1. Open the project folder (`artro`) in **VS Code**.
2. Open the terminal inside VS Code: click **Terminal** in the top menu, then select **New Terminal**.
3. Make sure the terminal uses **PowerShell** (you will usually see `PS` on the terminal line or a PowerShell dropdown in the terminal panel).

---

## First-Time Setup (Do Once)

1. Create a private Python environment named `artro` inside the project folder by typing this command and pressing **Enter**:
   ```powershell
   python -m venv artro
   ```

2. Turn on (`activate`) the `artro` environment in PowerShell:
   ```powershell
   artro\Scripts\Activate.ps1
   ```
   You should see `(artro)` at the start of the terminal line.

   > **If Windows blocks the activation script:** Run this command once to allow local scripts for the current user, then run `artro\Scripts\Activate.ps1` again:
   > ```powershell
   > Set-ExecutionPolicy -ExecutionPolicy RemoteSigned -Scope CurrentUser
   > ```

3. Tell VS Code to use the `artro` Python environment:
   * Press **Ctrl + Shift + P** to open the Command Palette.
   * Type **Python: Select Interpreter** and press **Enter**.
   * Choose the option that shows `artro\Scripts\python.exe`.

4. Install the required app package (`streamlit`):
   ```powershell
   python -m pip install -r requirements.txt
   ```

---

## Starting the App (Every Time You Use It)

1. Check that `(artro)` appears at the start of your PowerShell terminal line. If it does not, run:
   ```powershell
   artro\Scripts\Activate.ps1
   ```
2. Start the app:
   ```powershell
   python -m streamlit run Home.py
   ```
3. Your web browser should open automatically to the app (usually `http://localhost:8501`). If it does not open on its own, copy the `http://localhost:8501` address shown in the terminal and paste it into your browser.
4. Use the left sidebar to pick **Home**, **Emergency**, **Non-Emergency**, or **Anesthesia**, then select a calculator from the dropdown menu where available.

---

## Stopping the App

* Click inside the VS Code terminal and press **Ctrl + C**.

---

## Quick Troubleshooting on Windows

* **`No module named 'streamlit'`:** The `artro` environment is not turned on in that terminal window. Run `artro\Scripts\Activate.ps1`, then run `python -m streamlit run Home.py`.
* **`python` is not recognized:** Python may not be installed or added to Windows PATH. Install Python from `python.org` and check **Add python.exe to PATH** during installation, then restart VS Code.
* **Changes to the app do not appear:** Save your file in VS Code (**Ctrl + S**), then check the browser tab.
