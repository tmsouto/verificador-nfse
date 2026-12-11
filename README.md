# Verificador de NFS-e

Página para conferir notas fiscais de serviço: lê PDF, imagem ou XML, consulta se o prestador é optante do Simples Nacional ou SIMEI (BrasilAPI / CNPJ.ws) e confere se o código de tributação bate com a NBS (planilha da Reforma Tributária, LC 214/2025). Também identifica NF de comunicação, boleto e NF-e de produto.

Link: https://tmsouto.github.io/verificador-nfse/

As notas são lidas no navegador de quem usa; nada é enviado, exceto o CNPJ para a consulta do Simples.

## Como atualizar
- `src/template.html`: código da página (marcadores `__DATA__`, `__PDFJS__`, `__PDFW__`, `__XLSX__`).
- `src/gerar-dados-planilha.py planilha.xlsx src/nbs.json`: regenera os dados de NBS a partir da planilha.
- `npm i pdfjs-dist@3.11.174 xlsx@0.18.5` e depois `python3 src/build.py index.html node_modules`: monta a página final, embutindo pdf.js 3.11.174 e SheetJS 0.18.5 (de `pdfjs-dist` e `xlsx` no npm) e os dados de NBS.
