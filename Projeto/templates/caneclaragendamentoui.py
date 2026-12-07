
import streamlit as st
import time
from datetime import datetime
from zoneinfo import ZoneInfo
from service import Service


class CancelarAgendamentoUI:

    @staticmethod
    def main():
        st.header("Cancelar Agendamento")

        id_cliente = st.session_state["usuario_id"]

        horarios = Service.horario_listar_cliente(id_cliente)

        agora = datetime.now(
            ZoneInfo("America/Sao_Paulo")
        ).replace(tzinfo=None)

        cancelaveis = []

        for horario in horarios:
            if horario.get_data() > agora and not horario.get_confirmado():
                cancelaveis.append(horario)

        if len(cancelaveis) == 0:
            st.info("Você não possui agendamentos disponíveis para cancelamento.")
            return

        horario = st.selectbox(
            "Selecione o agendamento que deseja cancelar:",
            cancelaveis
        )

        profissional = Service.profissional_listar_id(
            horario.get_id_profissional()
        )

        servico = Service.servico_listar_id(
            horario.get_id_servico()
        )

        st.subheader("Dados do agendamento")

        st.write(
            "Data:",
            horario.get_data().strftime("%d/%m/%Y")
        )

        st.write(
            "Horário:",
            horario.get_data().strftime("%H:%M")
        )

        if profissional is not None:
            st.write("Profissional:", profissional.get_nome())

        if servico is not None:
            st.write("Serviço:", servico.get_descricao())

        st.warning("Deseja realmente cancelar este agendamento?")

        if st.button("Cancelar agendamento"):
            try:
                Service.horario_cancelar_cliente(
                    horario.get_id(),
                    id_cliente
                )

                st.success("Agendamento cancelado com sucesso!")

                time.sleep(2)
                st.rerun()

            except ValueError as erro:
                st.error(str(erro))
