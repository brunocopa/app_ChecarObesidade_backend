

/*
  --------------------------------------------------------------------------------------
  Função para obter a lista de condições físicas existente do servidor via requisição GET
  --------------------------------------------------------------------------------------
*/
const getListCondicoesFisicas = async () => {
  let url = 'http://127.0.0.1:5000/condicoes_fisicas';
  fetch(url, {
    method: 'get',
  })
    .then((response) => response.json())
    .then((data) => {
      data.condicoes_fisicas.forEach(item => insertListCondicoesFisicas(item))
    })
    .catch((error) => {
      console.error('Error:', error);
    });
}




/*
  --------------------------------------------------------------------------------------
  Chamada da função para carregamento inicial dos dados
  --------------------------------------------------------------------------------------
*/


getListCondicoesFisicas()



/*
  --------------------------------------------------------------------------------------
  Função para colocar uma meta na lista do servidor via requisição POST
  --------------------------------------------------------------------------------------
*/
const postMeta = async (inputCodMeta, inputDescMeta, inputCritAceite, inputObservacao, inputPrazo, inputStatus, inputAno) => {
  const formData = new FormData();
  formData.append('codigo', inputCodMeta);
  formData.append('descricao', inputDescMeta);
  formData.append('criterio_aceite', inputCritAceite);
  formData.append('observacoes', inputObservacao);
  formData.append('prazo', inputPrazo);
  formData.append('status', inputStatus);
  formData.append('ano', inputAno);

  let url = 'http://127.0.0.1:5000/meta';
  fetch(url, {
    method: 'post',
    body: formData
  })
    .then((response) => response.json())
    .catch((error) => {
      console.error('Error:', error);
    });
}

/*
  --------------------------------------------------------------------------------------
  Função para colocar uma condição física na lista do servidor via requisição POST
  --------------------------------------------------------------------------------------
*/
const postCondicaoFisica = async (inputGender, inputAge, inputHeight, inputWeight, inputFamilyObesity, inputFavc, inputFcvc, inputNcp, inputCaec, inputSmoke, inputCh2o, inputScc, inputFaf, inputTue, inputCalc, inputMtrans) => {
  const formData = new FormData();
  formData.append('gender', inputGender);
  formData.append('age', inputAge);
  formData.append('height', inputHeight);
  formData.append('weight', inputWeight);
  formData.append('familyObesity', inputFamilyObesity);
  formData.append('favc', inputFavc);
  formData.append('fcvc', inputFcvc);
  formData.append('ncp', inputNcp);
  formData.append('caec', inputCaec);
  formData.append('smoke', inputSmoke);
  formData.append('ch2o', inputCh2o);
  formData.append('scc', inputScc);
  formData.append('faf', inputFaf);
  formData.append('tue', inputTue);
  formData.append('calc', inputCalc);
  formData.append('mtrans', inputMtrans);

  let url = 'http://127.0.0.1:5000/condicao_fisica';
  return fetch(url, {
    method: 'post',
    body: formData
  })
    .then((response) => response.json())
    .catch((error) => {
      console.error('Error:', error);
    });
}




/*
  --------------------------------------------------------------------------------------
  Função para criar um botão close para cada item da lista
  --------------------------------------------------------------------------------------
*/
const insertButton = (parent) => {
  let span = document.createElement("span");
  let txt = document.createTextNode("\u00D7");
  span.className = "close";
  span.appendChild(txt);
  parent.appendChild(span);
}





/*
  --------------------------------------------------------------------------------------
  Função para remover uma meta da lista de acordo com o click no botão close
  --------------------------------------------------------------------------------------
*/
const removeElement = () => {
  let close = document.getElementsByClassName("close");
  // var table = document.getElementById('myTable');
  let i;
  for (i = 0; i < close.length; i++) {
    close[i].onclick = function () {
      let div = this.parentElement.parentElement;
      const codigoMeta = div.getElementsByTagName('td')[0].innerHTML
      if (confirm("Você tem certeza?")) {
        div.remove()
        deleteMeta(codigoMeta)
        alert("Removido!")
      }
    }
  }
}


/*
  --------------------------------------------------------------------------------------
  Função para deletar uma meta da lista do servidor via requisição DELETE
  --------------------------------------------------------------------------------------
*/
const deleteMeta = (codigo) => {
  console.log(codigo)
  let url = 'http://127.0.0.1:5000/meta?codigo=' + codigo;
  fetch(url, {
    method: 'delete'
  })
    .then((response) => response.json())
    .catch((error) => {
      console.error('Error:', error);
    });
}



/*
  --------------------------------------------------------------------------------------
  Função para adicionar uma nova condição física a partir do formulário
  --------------------------------------------------------------------------------------
*/
const novaCondicaoFisica = async () => {
  const campos = ['Gender', 'Age', 'Height', 'Weight', 'FamilyObesity', 'Favc', 'Fcvc', 'Ncp',
                  'Caec', 'Smoke', 'Ch2o', 'Scc', 'Faf', 'Tue', 'Calc', 'Mtrans'];
  const valores = campos.map(c => document.getElementById("novo" + c).value);

  const obrigatorios = ['Gender', 'FamilyObesity', 'Favc', 'Caec', 'Smoke', 'Scc', 'Calc', 'Mtrans'];
  if (obrigatorios.some(c => document.getElementById("novo" + c).value === '')) {
    alert("Preencha todos os campos de seleção!");
    return;
  }

  const resposta = await postCondicaoFisica(...valores);
  if (resposta && resposta.id) {
    alert("Condição física adicionada!\nNível de obesidade previsto: " + resposta.ObesityLevel);
    insertListCondicoesFisicas(resposta);
    campos.forEach(c => document.getElementById("novo" + c).value = '');
  } else {
    alert((resposta && (resposta.mesage || resposta.message)) || "Não foi possível adicionar a condição física.");
  }
}



/*
  --------------------------------------------------------------------------------------
  Função para inserir uma condição física na tabela apresentada
  --------------------------------------------------------------------------------------
*/
const insertListCondicoesFisicas = (item) => {
  const table = document.getElementById('tablecondicaoFisica');
  const row = table.insertRow();
  const valores = [item.id, item.gender, item.age, item.height, item.weight, item.familyObesity,
                   item.favc, item.fcvc, item.ncp, item.caec, item.smoke, item.ch2o, item.scc,
                   item.faf, item.tue, item.calc, item.mtrans, item.ObesityLevel];

  valores.forEach((valor, i) => {
    const cell = row.insertCell(i);
    cell.textContent = (valor === null || valor === undefined) ? '' : valor;
    if (i === valores.length - 1) cell.classList.add('previsto');
  });
  insertButton(row.insertCell(-1));

  row.querySelector('.close').onclick = () => {
    if (confirm("Você tem certeza?")) {
      row.remove();
      deleteCondicaoFisica(item.id);
      alert("Removido!");
    }
  };
}

/*
  --------------------------------------------------------------------------------------
  Função para deletar uma condição física do servidor via requisição DELETE
  --------------------------------------------------------------------------------------
*/
const deleteCondicaoFisica = (id) => {
  let url = 'http://127.0.0.1:5000/condicao_fisica?id=' + id;
  fetch(url, {
    method: 'delete'
  })
    .then((response) => response.json())
    .catch((error) => {
      console.error('Error:', error);
    });
}

