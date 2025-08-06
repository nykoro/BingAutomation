# 🔍 Bing Automation

Automação de buscas no Bing usando Python, Selenium e Microsoft Edge.

Este projeto executa 40 pesquisas automaticamente no Bing (útil, por exemplo, para ganhar pontos no Microsoft Rewards). As buscas são realizadas em uma janela real do navegador Edge, com intervalos personalizáveis.

OBS: Apesar de a tarefa diária ser de 30 pesquisas, coloquei 40 para ter uma pequena margem de erro uma vez que é comum algumas pesquisas não serem contabilizadas. Nos meus testes(Com 3, 5 e 8 segundos) de intervalo entre cada pesquisa, a que duração que teve mais sucesso de pesquisas contabilizadas foi de 8 segundos, mas você pode alterar isso caso tenha interesse e ver com que duração é melhor para sua necessidade.

---

## ⚙️ Tecnologias usadas

- Python 3.13.6
- Selenium
- Microsoft Edge WebDriver
- PyInstaller (para empacotar como .exe)

---

## 📦 Como usar

1. **Executável**
   - Baixe o `bing_automation.exe` na pasta `dist/`
   - Dê dois cliques para rodar
   - O Edge e o terminal serão abertos e as pesquisas irão iniciar, assim como nas imagens abaixo.
   - Ao fim, o Bing abrirá o painel de pontos e o terminal mostrará o tempo total de execução. 
   - Ao fim do programa ele se encerrará sozinho, tanto o terminal quanto o edge serão encerrados.

2. **Script**
   - Caso queira rodar o código `.py`, instale as dependências com:
     ```
     pip install selenium
     ```

---

## 🖼️ Imagens

### Execução das pesquisas:
![Execução no terminal](imgs/executandoPesquisas.png)

### Interface do Bing após as buscas:
![Pesquisas no Edge](imgs/executandoPainelPontuacao.png)

---

## 👨‍💻 Autor

**Nícolas Andrade**  
Contato: andradenicolas172@gmail.com

---

> Este projeto é para fins educativos e de aprendizado pessoal. Não é afiliado com a Microsoft nem com o programa Microsoft Rewards.
