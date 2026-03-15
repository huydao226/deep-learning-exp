# Layer Token Sandbox

Muc tieu cua thu muc nay la phan tich 1 dong du lieu di qua tokenizer va tung layer cua mot model Phi, tach biet hoan toan khoi repo nghien cuu.

## File chinh

- `analyze_phi_layers.py`: doc 1 row trong dataset, chay model Phi, va xuat bao cao layer-wise ra `outputs/`.

## Cach chay

```powershell
$env:USE_TF='0'
$env:TRANSFORMERS_NO_TF='1'
python analyze_phi_layers.py --row_index 0
```

Mac dinh script dung `microsoft/phi-1_5` vi no nhe hon va phu hop hon voi may co 6GB VRAM.

## Tuy chon huu ich

```powershell
python analyze_phi_layers.py --row_index 12 --with_prompt
python analyze_phi_layers.py --dataset enVent_val_Data.csv --row_index 3
python analyze_phi_layers.py --focus_token first
python analyze_phi_layers.py --model_id microsoft/phi-1_5 --device cuda
```

## Output

Moi lan chay se tao 2 file trong `outputs/`:

- `*.md`: bao cao de doc bang mat
- `*.json`: du lieu day du theo token va layer

No bao gom:

- tokenization cua cau
- hidden state / activation cua token duoc focus
- muc do thay doi qua tung layer
- top next-token predictions o layer cuoi
