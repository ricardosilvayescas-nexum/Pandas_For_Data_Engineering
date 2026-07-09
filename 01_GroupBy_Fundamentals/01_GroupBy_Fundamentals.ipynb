{
 "cells": [
  {
   "cell_type": "markdown",
   "id": "e102f501",
   "metadata": {},
   "source": [
    "🐼 PANDAS\n",
    "TEORÍA — BOLITAS Y PALITOS\n",
    "¿Qué es groupby()?\n",
    "\n",
    "Imagina la siguiente tabla:\n",
    "\n",
    "# Cliente | Canal | Venta\n",
    "Ana | WEB | 5000\n",
    "Luis | APP | 12000\n",
    "Carlos | WEB | 8000\n",
    "Laura | APP | 15000\n",
    "Pedro | WEB | 9000\n",
    "María | SUCURSAL | 30000\n",
    "\n",
    "# Cuando escribes:\n",
    "df.groupby(\"canal\")\n",
    "\n",
    "# Pandas NO suma inmediatamente.\n",
    "# Primero separa mentalmente la información.\n",
    "\n",
    "- WEB\n",
    "Ana\n",
    "Carlos\n",
    "\n",
    "- APP\n",
    "Luis\n",
    "Laura\n",
    "\n",
    "- SUCURSAL\n",
    "María\n",
    "\n",
    "# Después tú decides qué hacer.\n",
    "# Puedes:\n",
    "- sum(): Suma todos los registros del grupo\n",
    "- mean(): Calcula el promedio\n",
    "- count(): Cuenta registros\n",
    "- max(): Obtiene el valor maximo\n",
    "- min(): Obtiene el valor minimo\n",
    "\n",
    "# Es exactamente igual que en SQL:\n",
    "GROUP BY canal\n",
    "\n",
    "# Qué devuelve groupby()?\n",
    "- No devuelve una lista.\n",
    "- No devuelve un diccionario.\n",
    "- Devuelve un nuevo DataFrame resumido.\n",
    "- Piensa en un reporte."
   ]
  },
  {
   "cell_type": "code",
   "execution_count": 4,
   "id": "37f66fbb",
   "metadata": {},
   "outputs": [
    {
     "name": "stdout",
     "output_type": "stream",
     "text": [
      "  cliente     canal  monto\n",
      "0     Ana       WEB   5000\n",
      "1    Luis       APP  12000\n",
      "2  Carlos       WEB   8000\n",
      "3   Laura       APP  15000\n",
      "4   Pedro       WEB   9000\n",
      "5   Maria  SUCURSAL  30000\n"
     ]
    }
   ],
   "source": [
    "# 🐍 BLOQUE 1: Crear DataFrame\n",
    "\n",
    "import pandas as pd\n",
    "\n",
    "ventas = [\n",
    "    {\"cliente\":\"Ana\",\"canal\":\"WEB\",\"monto\":5000},\n",
    "    {\"cliente\":\"Luis\",\"canal\":\"APP\",\"monto\":12000},\n",
    "    {\"cliente\":\"Carlos\",\"canal\":\"WEB\",\"monto\":8000},\n",
    "    {\"cliente\":\"Laura\",\"canal\":\"APP\",\"monto\":15000},\n",
    "    {\"cliente\":\"Pedro\",\"canal\":\"WEB\",\"monto\":9000},\n",
    "    {\"cliente\":\"Maria\",\"canal\":\"SUCURSAL\",\"monto\":30000}\n",
    "]\n",
    "\n",
    "df = pd.DataFrame(ventas)\n",
    "\n",
    "print(df)\n",
    "\n",
    "\n",
    "# 1: ¿Cuántas filas tiene?\n",
    "# R: 6\n",
    "\n",
    "# 2 ¿Cuántas columnas tiene?\n",
    "# R: 3"
   ]
  },
  {
   "cell_type": "code",
   "execution_count": 5,
   "id": "65fd100d",
   "metadata": {},
   "outputs": [
    {
     "name": "stdout",
     "output_type": "stream",
     "text": [
      "                 cliente  monto\n",
      "canal                          \n",
      "APP            LuisLaura  27000\n",
      "SUCURSAL           Maria  30000\n",
      "WEB       AnaCarlosPedro  22000\n"
     ]
    }
   ],
   "source": [
    "# 🐍 BLOQUE 2: GROUPBY + SUM\n",
    "\n",
    "# - Agrupa por canal\n",
    "# - Calcula la suma de los montos por canal\n",
    "\n",
    "df_agrupado = df.groupby(\"canal\").sum()\n",
    "print(df_agrupado)\n",
    "\n",
    "# 1: ¿Con qué operación SQL lo compararías?\n",
    "# R: Separece mucho al comando Group by de SQL\n"
   ]
  },
  {
   "cell_type": "code",
   "execution_count": 6,
   "id": "ab201307",
   "metadata": {},
   "outputs": [
    {
     "name": "stdout",
     "output_type": "stream",
     "text": [
      "          cliente  monto\n",
      "canal                   \n",
      "APP             2      2\n",
      "SUCURSAL        1      1\n",
      "WEB             3      3\n"
     ]
    }
   ],
   "source": [
    "# 🐍 BLOQUE 3: GROUPBY + COUNT\n",
    "\n",
    "# - Contar clientes por canal.\n",
    "\n",
    "df_count = df.groupby(\"canal\").count()\n",
    "print(df_count)\n",
    "\n",
    "# 1: ¿Qué información obtiene una empresa?\n",
    "# R: El conteo de clientes por canal, lo que permite conocer la distribucion de clientes y la popularidad de cada canal de ventas."
   ]
  },
  {
   "cell_type": "code",
   "execution_count": null,
   "id": "3c5e71ef",
   "metadata": {},
   "outputs": [
    {
     "name": "stdout",
     "output_type": "stream",
     "text": [
      "13166.666666666666\n"
     ]
    }
   ],
   "source": [
    "# 🐍 BLOQUE 4: GROUPBY + MEAN\n",
    "\n",
    "# Promedio de ventas.\n",
    "df_promerio = df[\"monto\"].mean()\n",
    "print(df_promerio)\n",
    "\n",
    "# 1: ¿Dónde utilizarías este análisis?\n",
    "# Es muy util para conocer el promedio de ventas que se han generado, ya sea por canal o en general\n",
    "\n"
   ]
  },
  {
   "cell_type": "code",
   "execution_count": null,
   "id": "6c8dabbd",
   "metadata": {},
   "outputs": [
    {
     "name": "stdout",
     "output_type": "stream",
     "text": [
      "         cliente  monto\n",
      "canal                  \n",
      "APP         Luis  15000\n",
      "SUCURSAL   Maria  30000\n",
      "WEB        Pedro   9000\n"
     ]
    }
   ],
   "source": [
    "# 🐍 BLOQUE 5: GROUPBY + MAX\n",
    "\n",
    "# Venta máxima.\n",
    "df_max = df.groupby(\"canal\").max()\n",
    "print(df_max)\n",
    "\n",
    "# 1 - ¿Qué utilidad tendría?\n",
    "# R: Permite conocer la venta maxima por canal, lo que puede ayudar a identificar los canales mas rentables"
   ]
  },
  {
   "cell_type": "code",
   "execution_count": null,
   "id": "9e311952",
   "metadata": {},
   "outputs": [
    {
     "name": "stdout",
     "output_type": "stream",
     "text": [
      "         cliente  monto\n",
      "canal                  \n",
      "APP        Laura  12000\n",
      "SUCURSAL   Maria  30000\n",
      "WEB          Ana   5000\n"
     ]
    }
   ],
   "source": [
    "# 🐍 BLOQUE 6: GROUPBY + MIN\n",
    "# Venta mínima.\n",
    "\n",
    "df_min = df.groupby(\"canal\").min()\n",
    "print(df_min)\n",
    "# 1: ¿Por qué podría interesarle al negocio?\n",
    "# R: Permite conocer la venta minima por canal, lo que puede ayudar a identificar los canales menos rentables"
   ]
  },
  {
   "cell_type": "code",
   "execution_count": null,
   "id": "3de37c99",
   "metadata": {},
   "outputs": [
    {
     "name": "stdout",
     "output_type": "stream",
     "text": [
      "  cliente     canal  monto\n",
      "5   Maria  SUCURSAL  30000\n",
      "3   Laura       APP  15000\n",
      "1    Luis       APP  12000\n",
      "4   Pedro       WEB   9000\n",
      "2  Carlos       WEB   8000\n",
      "0     Ana       WEB   5000\n"
     ]
    }
   ],
   "source": [
    "# 🐍 BLOQUE 7: Ordenar resultados\n",
    "\n",
    "# sort_values()\n",
    "df_ordenado = df.sort_values(by=\"monto\", ascending=False)\n",
    "\n",
    "print(df_ordenado)\n",
    "# 1 - ¿Por qué un dashboard normalmente está ordenado?\n",
    "# R: Para que los usuarios puedan ver la informacion mas revelante, ya sea por las ventas mas altas o por las ventas mas bajas\n"
   ]
  },
  {
   "cell_type": "code",
   "execution_count": null,
   "id": "0f2bc42e",
   "metadata": {},
   "outputs": [
    {
     "name": "stdout",
     "output_type": "stream",
     "text": [
      "  cliente     canal  monto     IVA\n",
      "0     Ana       WEB   5000   800.0\n",
      "1    Luis       APP  12000  1920.0\n",
      "2  Carlos       WEB   8000  1280.0\n",
      "3   Laura       APP  15000  2400.0\n",
      "4   Pedro       WEB   9000  1440.0\n",
      "5   Maria  SUCURSAL  30000  4800.0\n"
     ]
    }
   ],
   "source": [
    "# 🐍 BLOQUE 8: Crear nueva columna\n",
    "\n",
    "# IVA = monto * 0.16\n",
    "\n",
    "df[\"IVA\"] = df[\"monto\"] * 0.16\n",
    "\n",
    "print(df)\n",
    "# 1 - ¿Por qué Pandas puede hacerlo sin utilizar for?\n",
    "# R: Pandas utiliza operaciones vectorizadas, lo que permite aplicar operaciones a columnas completas sin necesidad de bucles explicittos"
   ]
  },
  {
   "cell_type": "code",
   "execution_count": 31,
   "id": "063f4611",
   "metadata": {},
   "outputs": [
    {
     "name": "stdout",
     "output_type": "stream",
     "text": [
      "   Total ventas      Promedio  Máximo  Mínimo\n",
      "0         79000  13166.666667   30000    5000\n"
     ]
    }
   ],
   "source": [
    "# 🐍 BLOQUE 9: RETO\n",
    "\n",
    "# Construye un dashboard con:\n",
    "\n",
    "df_dashboard = pd.DataFrame({\n",
    "    \"Total ventas\": [df[\"monto\"].sum()],\n",
    "    \"Promedio\": [df[\"monto\"].mean()],\n",
    "    \"Máximo\": [df[\"monto\"].max()],\n",
    "    \"Mínimo\": [df[\"monto\"].min()]\n",
    "})\n",
    "\n",
    "print(df_dashboard)\n",
    "# - Todo utilizando Pandas.\n",
    "# - No utilizar ciclos."
   ]
  },
  {
   "cell_type": "markdown",
   "id": "767e22a7",
   "metadata": {},
   "source": [
    "📝 BITÁCORA\n",
    "¿Qué fue lo más fácil?\n",
    "R: todo se ve facil, un ejercicio se parecio mucho a lo que haciamos en python el ejecicio 9\n",
    "\n",
    "¿Qué fue lo más difícil?\n",
    "R: la parte de la manipulación de datos y la creación de dashboards\n",
    "\n",
    "¿Qué aprendí hoy que no sabía ayer?\n",
    "R: cómo utilizar pandas para realizar operaciones de análisis de datos de manera eficiente\n",
    "\n",
    "¿Qué tema quiero reforzar mañana?\n",
    "R: Quiero seguir aprendiendo de pandas paso a paso para poder entender que hace cada cosa\n",
    "\n",
    "Si Axity me llamara el lunes, ¿en qué tema me sentiría más fuerte y en cuál necesitaría estudiar más?\n",
    "R: Me siento un poco mas fuerte en la manipulacion de datos y en la creacion de dashboards, pero si necesito hacer mas ejercicio para tener la agilidad de poder hacerlos sin problemas y sin errores, ya que es un tema muy importante para el puesto de Data Engineer"
   ]
  }
 ],
 "metadata": {
  "kernelspec": {
   "display_name": "Python 3",
   "language": "python",
   "name": "python3"
  },
  "language_info": {
   "codemirror_mode": {
    "name": "ipython",
    "version": 3
   },
   "file_extension": ".py",
   "mimetype": "text/x-python",
   "name": "python",
   "nbconvert_exporter": "python",
   "pygments_lexer": "ipython3",
   "version": "3.13.7"
  }
 },
 "nbformat": 4,
 "nbformat_minor": 5
}
