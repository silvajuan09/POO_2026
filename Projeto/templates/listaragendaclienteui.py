import streamlit as st
import pandas as pd
from service import Service

class ListarAgendaClienteUI:
    def main():
        st.header("Listar Agenda do Cliente")
        clientes = Service.cliente_listar()

        if len(clientes) == 0:
            st.write("Nenhum cliente cadastrado.")
            return

        else:
            cliente = st.selectbox(
                "Selecione o cliente",
                clientes
            )

            horarios = Service.horario_listar_cliente(
                cliente.get_id()
            )

            if len(horarios) == 0:
                st.write("Não há horários cadastrados.")
                return

        dic = []

        for obj in horarios:
            profissional = Service.profissional_listar_id(obj.get_id_profissional())
            servico = Service.servico_listar_id(obj.get_id_servico())

            if profissional != None:
                profissional = profissional.get_nome()

            if servico != None:
                servico = servico.get_descricao()

            dic.append({
                "id": obj.get_id(),
                "data": obj.get_data(),
                "profissional": profissional,
                "serviço": servico
            })

        df = pd.DataFrame(dic)
        st.dataframe(df)