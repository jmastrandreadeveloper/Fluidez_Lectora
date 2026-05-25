from tabulate import tabulate as tb


def print_dataframe(titulo: str, df, num_filas: int = 5) -> None:
    print(titulo)
    tabla = tb(
        df.head(num_filas),
        headers='keys',
        tablefmt='fancy_grid',
        numalign='right',
        stralign='center',
        colalign=('center', 'center', 'right')
    )
    print(tabla)
