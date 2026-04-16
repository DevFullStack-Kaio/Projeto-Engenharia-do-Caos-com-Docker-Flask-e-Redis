# Engenharia do Caos com Docker, Flask e Redis

Projeto demonstrando testes de resiliência em sistemas distribuídos utilizando Engenharia do Caos.

## 📸 Demonstração

[Aplicação rodando](./img/Captura-tela.png)

Relatório Final – Engenharia do Caos (Atividade 05/06)
📌 Resumo Executivo

A aplicação foi executada com sucesso utilizando Docker Compose, integrando um serviço web em Flask com um banco de dados Redis em rede virtualizada, validado por meio do incremento persistente de acessos.

Foi realizado um experimento de Engenharia do Caos ao interromper o container Redis. Durante a interrupção, a aplicação retornou erro 500, evidenciando dependência direta do serviço de cache. Após restabelecer o container, a aplicação voltou a funcionar normalmente, demonstrando recuperação do sistema.

Após os testes, foi implementado mecanismo de resiliência na aplicação, incluindo retry automático e fallback local. Com isso, a aplicação deixou de retornar erro 500 em caso de indisponibilidade do Redis, passando a operar em modo degradado, garantindo continuidade do serviço.

🧠 Introdução

A Engenharia do Caos é uma prática que visa aumentar a resiliência de sistemas distribuídos por meio da simulação controlada de falhas. O objetivo é identificar pontos frágeis antes que problemas ocorram em ambiente de produção.

⚙️ Ambiente Utilizado
Docker / Docker Compose
Aplicação Web em Flask
Redis como serviço de cache
Navegador (http://localhost:8000)

🧪 Testes Realizados
🔴 Interrupção do serviço WEB
docker stop web

🟠 Interrupção do Redis
docker stop redis

🟡 Simulação de lentidão
docker update --cpus="0.2" web

🔵 Falha de rede
docker network disconnect bridge web

🚀 Melhorias Implementadas
Tratamento de erros (try/except)
Retry automático
Fallback local

💥 Resultados
Cenário	    Antes	    Depois
Redis OFF	Erro 500	Fallback funcionando
Redis ON	OK	        OK

🎯 Conclusão

A aplicação evoluiu de um sistema frágil para um sistema resiliente, capaz de suportar falhas sem interrupção total do serviço.

📚 Referências

BASIRI, Ali et al. Chaos Engineering. IEEE Software, 2016.

NETFLIX. Chaos Monkey. Disponível em: https://netflix.github.io/chaosmonkey/

GREMLIN. Chaos Engineering Platform. Disponível em: https://www.gremlin.com/

DOCKER INC. Documentation. Disponível em: https://docs.docker.com/

REDIS. Documentation. Disponível em: https://redis.io/docs/