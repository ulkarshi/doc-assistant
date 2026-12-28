# doc-assistant

A document assistant project for reading and processing banking documents in PDF and TXT formats.

## Documents

The following banking documents will be used in this project:

| Bank | Document |
|---|---|
| PASHA Bank | [Personal Banking – General Service Agreement](https://www.pashabank.az/storage/uploaded_files/OAlp/gsa-for-personal-banking-bilingual-ver-1-1-8.pdf) |
| AFB Bank | [Standard Terms and Conditions](https://afb.az/uploads/posts/2026/09/AFB_Bank_Standard_Terms_and_Conditions_EN%20d%C3%BCz%C9%99li%C5%9F.pdf) |
| ATB | [Standard Terms](https://atb.az/wp-content/uploads/2024/08/v1.0.8.pdf) |
| ATB | [ATB Card – Debit AZN Tariffs](https://atb.az/wp-content/uploads/2025/12/atb-tarifler-atb_card-debet-azn-mob-eng.pdf) |
| Central Bank of Azerbaijan | [Document](https://uploads.cbar.az/assets/281c201352e9ffeb9bb2ad0cf.pdf) |

## What it does

Reads `.txt` and `.pdf` files from a folder and saves their contents and metadata to `output.json`.

## Install

```powershell
python -m venv .venv
.venv\Scripts\Activate.ps1
pip install -r requirements.txt
```

## Run

```powershell
python main.py
```

Or specify another folder:

```powershell
python main.py my-folder
```

## Test

```powershell
python -m pytest
```