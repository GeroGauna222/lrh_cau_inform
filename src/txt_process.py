import pandas as pd

def txt_to_csv_celda(file_path, output_csv_path):
    """
    Convierte un archivo de texto delimitado por tabulaciones (.txt) a un archivo CSV (.csv).

    :param file_path: Ruta del archivo de entrada (.txt).
    :param output_csv_path: Ruta del archivo de salida (.csv).
    """
    try:
        # Leer el archivo de texto como un DataFrame
        df = pd.read_csv(file_path, 
                         sep='\t', 
                         encoding='utf-16', 
                         decimal=',',
                         skip_blank_lines=True,
                         header=None
                         )
        
        if df.shape[1] < 4:
            raise ValueError("El archivo no tiene suficientes columnas.")

        df = df.iloc[:, :4]
        # Renombrar las columnas
        df.columns = ["Etiqueta", "Índice", "Columna1", "Fuerza(kg)"]

        # Eliminar la primera fila (fila con índice 0)
        df = df.iloc[1:].reset_index(drop=True)

        # Eliminar la columna "Columna1"
        df = df.drop(columns=["Columna1"])

        # Restar 2 a la columna "Índice"
        df["Índice"] = pd.to_numeric(df["Índice"], errors='coerce')
        df = df.dropna(subset=["Índice"])
        df["Índice"] = df["Índice"].astype(int) - 2

        # Eliminar la columna de etiquetas repetidas
        df = df.drop(columns=["Etiqueta"])

        df["Fuerza(kg)"] = df["Fuerza(kg)"].fillna("0,000").astype(str)
        df["Fuerza(kg)"] = df["Fuerza(kg)"].str.replace(",", ".")
        df["Fuerza(kg)"] = pd.to_numeric(df["Fuerza(kg)"], errors='coerce').fillna(0)
        
        # Eliminar columnas vacías
        df = df.dropna(how='all', axis=1)
        
        # Guardar el DataFrame como un archivo CSV
        df.to_csv(output_csv_path, index=False, encoding='utf-8')
        
        print(f"Archivo convertido exitosamente en celda: {output_csv_path}")

        return output_csv_path
    
    except UnicodeDecodeError as e:
        print(f"Error al leer el archivo: {e}")
    except Exception as e:
        print(f"Error al convertir el archivo: {e}")

def dat_to_csv_celda(input_path, output_path, sep='\t'):
    """
    Convierte un archivo .dat a .csv
    Parámetros:
        input_path: Ruta del archivo .dat
        output_path: Ruta de salida para el archivo .csv
        sep: Separador del archivo .dat (por ejemplo '\t', ' ', ','), o None para inferencia automática
    """
    try:
        df = pd.read_csv(input_path, sep=sep, engine='python', encoding='utf-16', usecols=[1, 3], names=["Indices", "Fuerza(kg)"])
        df.replace(to_replace=r'^\s*$', value='0,000', regex=True, inplace=True)
        df["Fuerza(kg)"] = df["Fuerza(kg)"].str.replace(',', '.').astype(float)
        df.to_csv(output_path, index=False)
        print(f"Archivo convertido exitosamente: {output_path}")
        return output_path
    except Exception as e:
        print(f"Error durante la conversión: {e}")

def txt_to_csv_jump(file_path, output_csv_path):
    """
    Convierte un archivo separado por tabulaciones (.tsv) en un archivo CSV.
    
    Parámetros:
    - input_file (str): Nombre del archivo de entrada (.tsv o similar).
    - output_file (str): Nombre del archivo de salida (.csv).
    - columnas (list, opcional): Lista de nombres de columnas. Si es None, se usan valores por defecto.
    
    Retorna:
    - df (DataFrame): El DataFrame procesado.
    """
    try:
        # Cargar el archivo TXT
        df = pd.read_csv(file_path, 
                            encoding='utf-8', 
                            sep="\t", 
                            header=None, 
                            dtype=str
                            )

        # Opcional: Definir nombres de columnas
        df.columns = ["X (D)", "Y (D)", "Z (D)", "X (I)", "Y (I)", "Z (I)", "NaN"]

        # Eliminar la columna "NaN"
        df = df.drop(columns=["NaN"])

        # Reemplazar comas por puntos en los valores numéricos
        df = df.applymap(lambda x: x.replace(",", ".") if isinstance(x, str) else x)

        # Convertir todo a tipo float
        df = df.astype(float)

        # Guardar en CSV con comas como separador
        df.to_csv(output_csv_path, index=False)

        print(f"Archivo convertido exitosamente: {output_csv_path}")
    except UnicodeDecodeError as e:
        print(f"Error al leer el archivo: {e}")
    except Exception as e:
        print(f"Error al convertir el archivo: {e}")

    return df

def txt_to_csv_cic(file_path, output_csv_path):
    """
    Convierte un archivo .txt en un archivo CSV.
    
    Parámetros:
    - input_file (str): Nombre del archivo de entrada.
    - output_file (str): Nombre del archivo de salida (.csv).
    
    Retorna:
    - df (DataFrame): El DataFrame procesado.
    """
    try:
        # Cargar el archivo TXT
        df = pd.read_csv(file_path, 
                         encoding='latin1', 
                         sep=";", 
                         header=0, 
                         )

        # Reemplazar comas por puntos en los valores numéricos
        df = df.applymap(lambda x: x.replace(",", ".") if isinstance(x, str) else x)

        # Convertir todo a tipo float
        df = df.astype(float)

        # Guardar en CSV con comas como separador
        df.to_csv(output_csv_path, index=False)

        print(f"Archivo convertido exitosamente: {output_csv_path}")
    except UnicodeDecodeError as e:
        print(f"Error al leer el archivo: {e}")
    except Exception as e:
        print(f"Error al convertir el archivo: {e}")

    return df