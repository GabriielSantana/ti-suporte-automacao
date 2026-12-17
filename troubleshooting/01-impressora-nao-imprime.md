# Incidente: impressora de rede não imprime

## Sintoma
Usuário envia documento para a impressora do setor e nada sai; a fila mostra o trabalho como "em impressão" indefinidamente.

## Hipóteses
1. Impressora desligada ou sem papel/toner
2. IP da impressora mudou (DHCP) e a porta do Windows aponta para o endereço antigo
3. Serviço Spooler travado na estação
4. Driver corrompido

## Testes
- Painel da impressora: ligada, sem erro, com papel
- `ping` no IP configurado na porta da impressora: sem resposta
- Página de configuração da impressora: IP atual diferente do configurado

## Causa raiz
A impressora estava com IP dinâmico; após uma queda de energia, o DHCP entregou outro endereço e todas as estações passaram a imprimir para o IP antigo.

## Solução
1. Reservar IP fixo para a impressora no servidor DHCP (pelo MAC)
2. Atualizar a porta TCP/IP nas estações para o IP reservado
3. Limpar a fila e reiniciar o serviço Spooler onde havia trabalhos presos

## Prevenção
Toda impressora de rede entra no inventário com IP reservado e etiqueta com o endereço; checklist de instalação atualizado.
