# Publicar el repositorio en GitHub

El proyecto ya tiene **Git inicializado** y un commit en la rama `main`.

## 1. Crear el repositorio vacío en GitHub

1. Abre [github.com/new](https://github.com/new).
2. **Nombre:** `uraba-supply-analytics`
3. **Visibilidad:** Público
4. **No** marques “Add a README” (ya existe en local).
5. Crear repositorio.

## 2. Empujar desde tu PC

En PowerShell:

```powershell
cd "C:\Users\Edwin Trujillo\Documents\uraba-supply-analytics"
git remote add origin https://github.com/etrumes/uraba-supply-analytics.git
git push -u origin main
```

Si `remote origin already exists`:

```powershell
git remote set-url origin https://github.com/etrumes/uraba-supply-analytics.git
git push -u origin main
```

Autentícate con tu cuenta **etrumes** (navegador o token).

## 3. Comprobar

- URL esperada: https://github.com/etrumes/uraba-supply-analytics
- Debe verse `data/synthetic/generate_synthetic.py` y la carpeta `docs/`.

**Nota:** Los CSV generados viven en `data/synthetic/output/` y están en `.gitignore` (se regeneran con semilla `42`).