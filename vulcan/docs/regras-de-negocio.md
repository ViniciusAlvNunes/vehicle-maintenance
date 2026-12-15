# Regras de negócio — primeira versão

1. Cálculos de manutenção serão executados no backend.
2. O vencimento ocorrerá quando o limite de quilometragem OU o limite de tempo for atingido.
3. O histórico de manutenções será preservado; uma nova manutenção não apagará registros anteriores.
4. Leituras de hodômetro não poderão diminuir, exceto por fluxo explícito de correção.
5. Valores monetários serão armazenados em centavos.
6. Consultas e alterações deverão respeitar o usuário proprietário dos dados.
