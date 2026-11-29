
import streamlit as st
import pandas as pd
from service import Service


class AgendaSemanaAdminUI:

    @staticmethod
    def main():
        st.header("Agenda da Semana")
        horarios = Service.horario_listar_agenda_semana()

        if len(horarios) == 0:
            st.info("Não existem horários agendados para os próximos sete dias.")
            return

        dados = []
        for obj in horarios:
            cliente = Service.cliente_listar_id(obj.get_id_cliente())
            servico = Service.servico_listar_id(obj.get_id_servico())
            profissional = Service.profissional_listar_id(obj.get_id_profissional())

            dados.append({
                "id": obj.get_id(),
                "data": obj.get_data().strftime(
                    "%d/%m/%Y"
                ),
                "hora": obj.get_data().strftime(
                    "%H:%M"
                ),
                "cliente": (
                    cliente.get_nome()
                    if cliente is not None
                    else "Não encontrado"
                ),
                "descrição do serviço": (
                    servico.get_descricao()
                    if servico is not None
                    else "Não encontrado"
                ),
                "profissional": (
                    profissional.get_nome()
                    if profissional is not None
                    else "Não encontrado"
                )
            })

        st.metric("Total de horários agendados", len(dados))

        df = pd.DataFrame(dados)

        st.dataframe(
            df,
            use_container_width=True,
            hide_index=True
        )
