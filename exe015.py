dias = int(input("Dias alugados: "))
km = float(input("Km rodados: "))


print(f"Valor total: R$ {(dias * 60) + (km*0.15):.2f}")

# Os módulos do change velocity leva quality gates, nome da aplicação, Jira, etc. até o change velocity.
# Ao abrir um chamado no change velocity, tem que ter o nome do app (geralmente utilizado nome da vila ex: Dev - Pis, Devops BIA): adquirir & emprestar
# Repositórios GitHub: https://github.com/Bradesco-Core/brai-bff-xpto-exemplokt
# Projeto no Jira: BRAINC
# Grupo de acesso aos repositórios no ServiceNow: DS-GP 747 - EMPRESTIMOS - BRAIN III - MTZ
# Abrir service-now na página da change:
# Ferramentas > Bradesco > Ir na malinha (segunda opção do lado esquerdo) > Ferramentas > Tudo > Selecionar a opção. Ex: Jira Bradesco Datacenter > Na aba planos, filtrar pelo ID nativo:
# Ir na aba planos > ID Nativo (três pontos///////////) > filtrar pela chave do Jira e aparecerá o nome do Jira > Clicar no Credito dia a dia | Cloud  > Ir em APPs > Clicar na aplicação > Ir na aba planos
# E verificar se a chave do Jira está lá > Ir em Repositórios  > Associar repositórios > filtrar pelo repositório e clicar em associate repository
# Sempre associar de 1 dia antes e importar os dados > Depois, clicar nos três pontos no nome da aplicação > filtrar pela aplicação > Clicar em configurar > Configurar automaticamente com o token existente
# Após configurar, o status altera para: configurado > 
# Na sub-imp a branch é criada e é possível acessar através dela
# Tem que ter ocorrido o self-update nos ultimos 3 meses
# Após tudo isso, o módulo do change velocity vai até os commits do github e busca o número da SUB-IMP. O número, por exemplo, tem que ser LEAP-862.
# Implantação ci/cd release: As vezes o cabra não faz o os jobs de homologação, etc e acaba quebrando
# Quando voltamos para a sub-imp no Jira, ele tem que estar populado do GitHub. Logo, terá alguma coisa quebrada que será necessário efetuar o troubleshooting. Quando não está populada e não tem os comentários
# é 90% de certeza de que não dará boa. Os comentários, nos dará uma ideia de que a integração estará funcionando corretamente ou não. Caso o status da sub-imp esteja como status errado, as vezes, acontece da sub-imp não estar
# com o status finalizado. 
# Logo nos primeiros erros conhecidos, o P.O precisa finalizar 
# PO Precisa finalizar o test plano/test execution
# As seguintes historias e/ou sub-imps não estão com status correto no Jira. XPTO-0000. Solução: "Forçar" atualização do card, editando-o e incluindo um ponto tanto no título quanto na descrição.
# Aguardar uns minutos e conferir se o bug foi resolvido. 

# * Avaliação e riscos é obrigatório. SOlução: Time precisa fazer o preenchimento da avaliação de riscos. 

# *Change não encontra o artefato correto. *Campos do service now não são preenchidos na sub-imp. Estes e outros erros conhecidos são solucionados fazendo troubleshooting pelo roadmap que apresentamos a seguir.


#Estudo de caso:
#Problema ao preencher o campo da change (plano de ação).
# * Primeiro ponto: Verificar se o repositório está configurado corretamente? Ir na página do Change Velocity, mesmo lugar onde está configurado o app (clicar na maletinha) > Ir em ferramentas GitHub > Repositórios > Clicar em Repositórios nos tres pontos e buscar pelo repositório
# * As pipeline estão configuradas corretamente?: Ir em pipelines > Buscar pelo repo que estão configuradas certinho > Para poder achar, tem que ir no repositório novamente 
# * O ID filtrado com transformed payload na tabela sv_devops_tool está correto? Ir em Repositórios e verificar se o ID está correto. Tem que buscar pelo sn_devops_inboud_event.LIST (EM MAIUSCULO). Abrirá outra aba. Ir em carga transforda > Contém > nome do repo e executar.
# * O commit relacionado possui a versão do sub-imp? Ir em actions no Github > Ir na execução que terá a mudança > E ir no commit > 