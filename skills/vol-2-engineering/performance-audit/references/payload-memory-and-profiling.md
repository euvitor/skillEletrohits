# Payload, Memória e Profiling de CPU/Rede

## 1. Redução de Payload e Tráfego de Rede

- Remova campos não utilizados das respostas JSON/GraphQL (especialmente em listagens).
- Garanta compressão HTTP (`gzip` / `brotli`) para respostas textuais acima de alguns KB.
- Em clientes Web/Mobile, carregue módulos pesados sob demanda (*lazy loading* / code splitting) e evite enviar dados inteiros do servidor quando a tela precisa de um resumo.

## 2. Memória e Processamento de Grandes Volumes

- **Nunca carregue arquivos ou tabelas inteiras em memória** para exportar CSV/PDF ou processar lotes: use **streaming**, iteradores em chunks (*batching* de 500–1000 registros) ou cursores de banco.
- **Vazamentos Clássicos**:
  - Caches em memória (`Map`, `dict`, listas estáticas) sem limite de tamanho (use política LRU com capacidade máxima).
  - Event listeners, timers, conexões de banco ou streams abertos sem `close`/`finally`/cleanup.
- **Pools de Conexão**: confirme que clientes HTTP e bancos reutilizam pools configurados em vez de abrir nova conexão TCP/TLS por requisição.

## 3. Verificação Mensurável (Antes vs. Depois)

Documente pelo menos 1 métrica objetiva antes e depois da mudança:
- Número de queries SQL por requisição;
- Tempo de execução (`EXPLAIN ANALYZE` ou latência p50/p95);
- Tamanho do payload em KB ou uso de memória de pico.
