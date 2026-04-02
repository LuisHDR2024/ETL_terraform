import sys
import logging
from awsglue.utils import getResolvedOptions
from pyspark.context import SparkContext
from awsglue.context import GlueContext
from awsglue.job import Job

# Parámetros del job
args = getResolvedOptions(sys.argv, ['JOB_NAME'])

# Contextos
sc = SparkContext()
glueContext = GlueContext(sc)
spark = glueContext.spark_session

# Inicializar job
job = Job(glueContext)
job.init(args['JOB_NAME'], args)

# Activar envio de logs a cloudwatch
logger = glueContext.get_logger()

# enviar logs simples
logger.info("Inicio del job")
logger.info(f"Job Name: {args['JOB_NAME']}")

try:
    # Aquí va tu lógica ETL
    logger.info("Ejecutando proceso ETL...")

    # Ejemplo dummy
    data_count = 100  # reemplaza por algo real
    logger.info(f"Cantidad de registros procesados: {data_count}")

    logger.info("✅ Proceso completado correctamente")

except Exception as e:
    logger.error("❌ Error en el job")
    logger.error(str(e))
    raise e

finally:
    job.commit()
    logger.info("📌 Job finalizado")