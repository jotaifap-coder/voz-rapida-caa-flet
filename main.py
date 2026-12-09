import json, os, flet as ft

ARQUIVO = "frases_pcd.json"

FRASES_INICIAIS = [
    {"texto": "PRECISO DE AJUDA", "cor": ft.Colors.RED_700},
    {"texto": "ESTOU COM SEDE", "cor": ft.Colors.BLUE_700},
    {"texto": "ESTOU COM DOR", "cor": ft.Colors.ORANGE_800},
    {"texto": "TUDO BEM / SIM", "cor": ft.Colors.GREEN_700},
]

def main(page: ft.Page):
    page.title = "Voz Rápida - Acessibilidade"
    page.theme_mode = ft.ThemeMode.LIGHT
    page.padding = 16

    dados = json.load(open(ARQUIVO, encoding="utf-8")) if os.path.exists(ARQUIVO) else FRASES_INICIAIS.copy()
    editando_idx = None

    campo_frase = ft.TextField(
        label="Nova frase rápida",
        text_size=18,
        expand=True,
    )
    seletor_cor = ft.Dropdown(
        width=130,
        value=ft.Colors.BLUE_700,
        options=[
            ft.dropdown.Option(ft.Colors.BLUE_700, "Azul"),
            ft.dropdown.Option(ft.Colors.RED_700, "Urgente"),
            ft.dropdown.Option(ft.Colors.GREEN_700, "Verde"),
            ft.dropdown.Option(ft.Colors.PURPLE_700, "Roxo"),
        ],
    )
    aviso_voz = ft.SnackBar(content=ft.Text("", size=22, weight=ft.FontWeight.BOLD))
    page.overlay.append(aviso_voz)

    lista_cartoes = ft.Column(spacing=12, scroll=ft.ScrollMode.AUTO, expand=True)

    def salvar_arquivo():
        json.dump(dados, open(ARQUIVO, "w", encoding="utf-8"), indent=2, ensure_ascii=False)

    def falar_frase(texto):
        aviso_voz.content.value = f"🔊 {texto}"
        aviso_voz.open = True
        page.update()

    def atualizar_tela():
        lista_cartoes.controls.clear()
        for idx, item in enumerate(dados):
            lista_cartoes.controls.append(
                ft.Container(
                    bgcolor=item["cor"],
                    border_radius=12,
                    padding=14,
                    on_click=lambda e, t=item["texto"]: falar_frase(t),
                    content=ft.Row(
                        alignment=ft.MainAxisAlignment.SPACE_BETWEEN,
                        controls=[
                            ft.Text(
                                item["texto"],
                                color=ft.Colors.WHITE,
                                size=20,
                                weight=ft.FontWeight.BOLD,
                                expand=True,
                            ),
                            ft.Row(
                                spacing=0,
                                controls=[
                                    ft.IconButton(
                                        icon=ft.Icons.EDIT,
                                        icon_color=ft.Colors.WHITE,
                                        icon_size=26,
                                        tooltip="Editar frase",
                                        on_click=lambda e, i=idx: editar(i),
                                    ),
                                    ft.IconButton(
                                        icon=ft.Icons.DELETE,
                                        icon_color=ft.Colors.WHITE,
                                        icon_size=26,
                                        tooltip="Excluir frase",
                                        on_click=lambda e, i=idx: deletar(i),
                                    ),
                                ],
                            ),
                        ],
                    ),
                )
            )
        page.update()

    def salvar(e):
        nonlocal editando_idx
        texto = campo_frase.value.strip().upper()
        if not texto:
            return

        registro = {"texto": texto, "cor": seletor_cor.value}

        if editando_idx is None:
            dados.append(registro) 
        else:
            dados[editando_idx] = registro 
            editando_idx = None
            btn_salvar.content = "Adicionar"

        campo_frase.value = ""
        salvar_arquivo()
        atualizar_tela()

    def editar(idx):
        nonlocal editando_idx
        editando_idx = idx
        campo_frase.value = dados[idx]["texto"]
        seletor_cor.value = dados[idx]["cor"]
        btn_salvar.content = "Atualizar"
        page.update()

    def deletar(idx):
        dados.pop(idx) 
        salvar_arquivo()
        atualizar_tela()

    btn_salvar = ft.Button("Adicionar", on_click=salvar, height=52)

    page.add(
        ft.Text("Voz Rápida (CAA)", size=26, weight=ft.FontWeight.BOLD),
        ft.Text("Toque no cartão para exibir/comunicar:", size=15, color=ft.Colors.GREY_700),
        ft.Row([campo_frase, seletor_cor]),
        ft.Row([btn_salvar], alignment=ft.MainAxisAlignment.END),
        ft.Divider(),
        lista_cartoes,
    )

    atualizar_tela()

ft.run(main)
