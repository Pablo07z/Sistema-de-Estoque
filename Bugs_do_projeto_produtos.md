# Bugs do projeto: Sistema de Estoque

Catálogo dos principais bugs que apareceram durante o desenvolvimento do sistema de estoque (Python + Tkinter + JSON): o que vi acontecer, porquê acontecia, como foi corrigido e o que eu levei de lição.


## Bug 01: Produto excluído voltava a aparecer.

**Sintoma:** depois de excluir um produto, ele voltava a aparecer no arquivo assim que eu cadastrava outro produto.

**Mensagem de erro:** sem mensagem de erro. O programa rodava normalmente; o problema só aparecia no conteúdo do `dados de produtos.json`.

**Onde estava:** no `registrar_produto`, que trabalhava com uma lista de produtos antiga, guardada em memória, em vez da lista lida do arquivo no momento do cadastro.

**Como achei:** Ao fazer um cadastro e verificar o arquivo, vi que o produto que tinha sido removido manualmente do arquivo havia voltado.

**Causa:** a lista ficou guardada na memória com o conteúdo de quando o programa abriu. Ao cadastrar, o código adicionava o novo produto nessa lista **antiga** e regravava o arquivo inteiro (o modo `"w"` apaga tudo e escreve do zero). Então o que tinha sido excluído nesse meio-tempo voltava junto. O arquivo é a fonte da verdade, e a lista em memória era uma cópia velha dele.

**Correção:** a lista agora é lida do arquivo na hora do cadastro (dentro da `validacao`) e passada como parâmetro para o `registrar_produto`.

![Trecho corrigido](imagens/bug-01-produto-ressucita.png)

**Lição:** quando o dado vive num arquivo, leia o arquivo na hora de usar. Uma cópia guardada por muito tempo fica desatualizada, e quem grava por cima apaga o que mudou.

---

## Bug 02: Tabela duplicada a cada busca.

**Sintoma:** a cada busca, aparecia uma nova tabela na tela, empilhada junto com as anteriores.

**Mensagem de erro:** sem mensagem de erro. O erro era visual.

**Onde estava:** na função de busca, que criava a `Tabela` dentro dela.

**Como achei:** quando o programa ficava um pouco mais lento e adicionava uma tabela por cima da outra quando uma busca era  feita.

**Causa:** `Tabela(...)` cria um widget novo (um `Treeview`) a cada vez que é executada. A tabela antiga não some sozinha: ela continua dentro do frame, e a cada busca nascia mais uma.

**Correção:** a tabela passou a ser criada **uma única vez**, na montagem da janela, e a busca só atualiza as linhas dela com `tabela_busca.carregar([produto])`.

![Trecho corrigido](imagens/bug-02-tabela-busca.png)
![Trecho corrigido](imagens/bug-02-tabela-busca-carregar.png)

**Lição:** criar o widget uma vez, atualizar o conteúdo sempre. Criar e atualizar são operações diferentes.

---

## Bug 03: Função de busca devolvia `None`

**Sintoma:** a busca por um produto quebrava com erro de `NoneType`.

**Mensagem de erro:**

```
TypeError: cannot unpack non-iterable NoneType object
```

**Onde estava:** no `procurar_produto_estoque`, na posição do `return` que avisava "produto não encontrado".

**Como achei:** no começo do desenvolvimento, quando o produto não era encontrado dentro do arquivo, o terminal mostrava esse erro.

**Causa:** um `return` dentro de um `for` encerra a função inteira na primeira volta do laço. Com o `return` de "não encontrado" no lugar errado (dentro do laço), a função terminava antes de percorrer a lista toda. E quando o laço nem chegava a rodar (lista vazia), a função acabava sem nenhum `return`, e o Python devolve `None` por padrão. O `fazer_busca` esperava três valores e tentava desempacotar esse `None`.

**Correção:** o `return` de "não encontrado" ficou **fora** do `for`, alinhado com ele. Assim ele só roda depois de a lista inteira ter sido verificada.

![Trecho corrigido](imagens/bug-03-return-produto.png)

**Lição:** `return` dentro de um laço sai da função inteira. A conclusão "não achei" só pode ser tirada depois que o laço termina. E função sem `return` devolve `None`.

---

## Bug 04: `.pack()` guardava `None` na variável

**Sintoma:** erro ao usar a variável de um widget (por exemplo, ler o texto de um campo de entrada).

**Mensagem de erro:**

```
AttributeError: 'NoneType' object has no attribute 'get'
```

**Onde estava:** na criação dos campos de entrada, onde eu criava e posicionava o widget na mesma linha.

**Como achei:** [PREENCHER: o traceback que você viu e como ligou ao `.pack()`. Se a mensagem foi diferente da acima, cole a sua.]

**Causa:** `pack()`, `grid()` e `place()` só **posicionam** o widget e devolvem `None`. Escrever `entrada = tk.Entry(frame).pack()` guarda esse `None` em `entrada`, e não o widget. O erro só aparecia mais tarde, quando o código tentava usar a variável, longe da linha que causou o problema.

**Correção:** criar e posicionar em duas linhas separadas.

![Trecho corrigido](imagens/bug-04-none-variavel.png)

**Lição:** crie o widget e guarde a variável; posicione em outra linha. O erro de `NoneType` costuma aparecer longe de onde nasceu, então vale perguntar "de onde veio esse `None`?".

---

## Bug 05: Mensagem nova sumia antes da hora

**Sintoma:** uma mensagem temporária podia desaparecer antes dos 5 segundos quando outra mensagem tinha acabado de aparecer.

**Mensagem de erro:** sem mensagem de erro. O `after_cancel`, quando recebe um valor que não é um ID de timer válido, simplesmente não cancela nada e não reclama.

**Onde estava:** na classe `Mensagens`, no cancelamento do timer da mensagem anterior.

**Como achei:** quando fiz os primeiros testes usando `print` no terminal e percebi que cada chamada era apagada antes da hora.

**Causa:** o `after` devolve um **ID** que identifica o timer agendado, e o `after_cancel` precisa desse ID. Eu estava passando o `label` em vez do ID, então nenhum timer era cancelado. O timer antigo disparava no horário dele e apagava a mensagem nova antes do tempo.

**Correção:** guardar o ID devolvido pelo `after` num dicionário (`dict_id`, uma entrada por label) e cancelar o timer antigo com esse ID.

![Trecho corrigido](imagens/bug-05-class-mensagem.png)
<!-- CodeSnap: o método Mensagens.mensagem_config inteiro, incluindo o dict_id. -->

**Lição:** quando uma função devolve um identificador, guarde-o. É ele que permite desfazer ou cancelar depois.

---

## Bug 06: A busca falhava, mas a tela e o dado ficavam com o produto antigo

**Sintoma:** depois de uma busca bem-sucedida, uma busca por um produto que não existe mostrava a mensagem de erro, mas a tabela continuava exibindo o produto anterior e o programa seguia "lembrando" dele (o botão Remover ainda poderia agir sobre esse produto).

**Mensagem de erro:** sem mensagem de erro.

**Onde estava:** no ramo de falha do `fazer_busca`, que mostrava a mensagem e dava `return` sem mexer no resto.

**Como achei:** coloquei um `print` dentro da condição da busca que falha e vi que a variável `resultado_busca` continuava com o valor da busca bem-sucedida anterior.

**Causa:** um atributo de classe só muda quando alguém **atribui** um valor novo a ele. No ramo de falha, o `return` vinha antes de qualquer atribuição, então ninguém atualizava o `resultado_busca`. A tabela, do mesmo jeito, só muda quando alguém chama `limpar()`. Tela e dado ficaram dessincronizados.

**Correção:** o ramo de falha passou a chamar `BuscarProduto.limpar_busca()`, que limpa a tabela, volta o `resultado_busca` para `None` e desabilita o botão Remover.

![Trecho corrigido](imagens/bug-06-fazer-busca-limpar-tabela.png)

**Lição:** toda mudança de estado precisa acontecer em **todos** os ramos do código, inclusive nos de erro. Tela e dado têm que andar juntos. E um `print` no ramo certo vale mais do que olhar só o resultado final.

---

## Bug 07: "Produto removido com sucesso" sem remover nada

**Sintoma:** ao clicar em Remover, a mensagem de sucesso aparecia, a tabela esvaziava e o botão desabilitava, mas o produto continuava no arquivo. Isso acontecia quando o arquivo era alterado por fora depois da busca.

**Mensagem de erro:** sem mensagem de erro. Era uma **falha silenciosa**: o código mentia dizendo que tinha dado certo.

**Onde estava:** no `remover_produto`, na versão que filtrava a lista com uma *list comprehension*, mantendo só quem **não** batia com o nome e o preço do produto guardado na busca.

**Como achei:** testando o cenário "buscar o produto, alterar o nome (ou a quantidade) direto no JSON e só então clicar em Remover". A mensagem dizia sucesso, mas o arquivo continuava igual.

**Causa:** o `resultado_busca` era uma "foto" do produto tirada na hora da primeira busca. Quando o arquivo mudava por fora, nenhum item da lista batia mais com a foto, e a list comprehension devolvia a lista idêntica antes da mudança. O código gravava essa lista igual e mostrava sucesso. Diferente do `lista.remove()`, que dá erro quando não acha o item, a comprehension segue em frente sem reclamar.

**Correção:** antes de remover, o `remover_produto` **pergunta ao arquivo** se o produto ainda existe (`procurar_produto_estoque`). Se não existe mais, mostra uma mensagem vermelha e limpa a busca. Se existe, remove o produto devolvido por essa checagem (o dado atual do arquivo) com `lista_produtos.remove(produto)`, grava e só então mostra o sucesso.

![Trecho corrigido](imagens/bug-07-remover-produto.png)


**Lição:** use a foto antiga só para **perguntar** ("esse produto ainda existe?") e o dado fresco para **agir** (remover). E nunca mostre "sucesso" sem ter confirmado que a operação aconteceu.

---

## Bugs menores

| Bug | Causa | Correção |
|---|---|---|
| `Tabela.carregar` chamada pela classe | chamar pela classe (`Tabela.carregar(...)`) não passa o `self`, então o Python não sabe qual tabela atualizar | chamar pelo objeto: `tabela_busca.carregar(...)` |
| `carregar` recebendo um dicionário | o método percorre uma lista; com um dicionário ele percorria as chaves (textos) | passar uma lista: `carregar([produto])` |
| `command` do botão sem argumentos | o botão chama a função sem argumentos, mas ela precisava de valores | usar `lambda` para chamar com os argumentos |
| `return` faltando na validação do nome | depois de mostrar o erro do nome, o código seguia validando o resto | adicionar `return` logo após a mensagem de erro |
| `after` recebendo texto | o `after` espera algo que ele possa chamar mais tarde, e eu estava passando um texto | passar uma função (`lambda: label.configure(text="")`) |
| `fg=` no lugar de `cor=` | o nome do argumento na chamada não batia com o parâmetro da função `mensagem_config` | usar o nome certo do parâmetro (`cor`) |
