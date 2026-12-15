# Modelagem inicial do banco

## Entidades
- usuarios: contas e credenciais (a autenticação será implementada em etapa própria).
- veiculos: veículos pertencentes a um usuário.
- componentes: itens de manutenção vinculados a um veículo.
- manutencoes: eventos históricos de manutenção de um componente.
- despesas: gastos do veículo, opcionalmente associados a uma manutenção.
- historico_quilometragem: leituras do hodômetro ao longo do tempo.

## Decisões
- Valores monetários são armazenados em centavos (`valor_centavos`).
- Quilometragens e intervalos são inteiros em quilômetros.
- Intervalos por km e por meses podem ser nulos individualmente; ao menos um deverá ser exigido pela validação da aplicação.
- As referências de última manutenção serão obtidas pelo histórico, preservando todos os registros.
- Restrições no banco impedem valores negativos e intervalos não positivos.
- O isolamento por usuário será aplicado nas consultas da API, não apenas na interface.
