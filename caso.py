import tkinter as tk
from tkinter import simpledialog, messagebox
from tkinter.scrolledtext import ScrolledText
#import boto3

CC_EMAILS_PREDEFINIDOS = [
    "dlgamboa@bancolombia.com.co",
    "LIDERES_GIOTI@bancolombia.com.co",
    "cgmmed@bancolombia.com.co",
    "Cloud_GIOTI@bancolombia.com.co"
]

SERVICIOS_AWS = {
    "ACM": "amazon-acm-service",
    "API Gateway": "api-gateway",
    "Athena": "amazon-athena",
    "Auto Scaling": "auto-scaling",
    "Bedrock": "service-bedrock",
    "Cloud9": "cloud9",
    "CloudFormation": "aws-cloudformation",
    "CloudFront": "amazon-cloudfront",
    "CloudHSM": "aws-cloud-hsm",
    "CloudShell": "service-cloudshell",
    "CloudTrail": "cloudtrail",
    "CloudWatch": "amazon-cloudwatch",
    "CodeArtifact": "service-codeartifact",
    "CodeBuild": "amazon-codebuild",
    "CodeCommit": "codecommit",
    "CodeDeploy": "codedeploy",
    "CodePipeline": "codepipeline",
    "Cognito": "amazon-cognito",
    "Config": "config-service",
    "Control Tower": "service-control-tower",
    "DataSync": "service-datasync",
    "Direct Connect": "aws-direct-connect",
    "DocumentDB": "service-documentdb-with-mongodb-compatibility",
    "DynamoDB": "amazon-dynamodb",
    "EBS": "amazon-elastic-block-store",
    "EC2": "amazon-elastic-compute-cloud-linux",
    "ECR": "service-container-registry-ecr",
    "ECS": "ec2-container-service",
    "EFS": "amazon-elastic-file-system",
    "EKS": "service-eks",
    "Elastic Beanstalk": "aws-elastic-beanstalk",
    "Elastic Load Balancing": "elastic-load-balancing",
    "ElastiCache": "amazon-elasticache",
    "EMR": "amazon-elastic-mapreduce",
    "EventBridge": "service-eventbridge",
    "Firewall Manager": "service-firewall-manager",
    "FSx": "service-fsx-for-windows-file-server",
    "Global Accelerator": "service-global-accelerator",
    "Glue": "aws-glue",
    "GuardDuty": "guardduty",
    "IAM": "aws-identity-and-access-management",
    "Inspector": "aws-inspector",
    "Kinesis": "amazon-kinesis",
    "KMS": "key-management-service",
    "Lake Formation": "service-lake-formation",
    "Lambda": "aws-lambda",
    "Macie": "service-macie",
    "Managed Grafana": "service-managed-service-for-grafana",
    "Managed Prometheus": "service-managed-service-for-prometheus",
    "MSK": "service-managed-streaming-for-kafka",
    "Neptune": "neptune",
    "OpenSearch": "service-opensearch-service-managed-cluster",
    "Organizations": "aws-organizations",
    "QuickSight": "amazon-quicksight",
    "RDS Aurora": "amazon-relational-database-service-aurora",
    "RDS MySQL": "amazon-relational-database-service-mysql",
    "RDS PostgreSQL": "amazon-relational-database-service-postgresql",
    "RDS SQL Server": "aws-relational-database-service-sql-server",
    "Redshift": "amazon-redshift",
    "Resource Explorer": "service-resource-explorer",
    "Route 53": "amazon-route53",
    "S3": "amazon-simple-storage-service",
    "Security Hub": "service-security-hub",
    "Secrets Manager": "secrets-manager",
    "SES": "amazon-simple-email-service",
    "Shield": "aws-shield",
    "SNS": "amazon-simple-notification-service",
    "SQS": "amazon-simple-queue-service",
    "Step Functions": "aws-step-functions",
    "Storage Gateway": "aws-storage-gateway",
    "Systems Manager": "systems-manager",
    "Textract": "service-textract",
    "Transfer Family": "service-transfer-for-sftp",
    "Trusted Advisor": "aws-trusted-advisor",
    "VPC": "amazon-virtual-private-cloud",
    "VPN": "amazon-virtual-private-network",
    "Transit Gateway": "service-vpc-transit-gateway",
    "Client VPN": "service-client-vpn",
    "Network Firewall": "service-network-firewall",
    "Network Manager": "service-network-manager",
    "WAF": "aws-web-application-firewall",
    "WorkSpaces": "amazon-workspaces"
}

def mostrar_comando(comando, titulo):

    ventana = tk.Toplevel(root)
    ventana.title(titulo)
    ventana.geometry("1200x700")

    txt = ScrolledText(
        ventana,
        wrap=tk.WORD
    )

    txt.pack(
        fill=tk.BOTH,
        expand=True
    )

    txt.insert("1.0", comando)

    root.clipboard_clear()
    root.clipboard_append(comando)
    root.update()

    messagebox.showinfo(
        "Copiado",
        "El comando fue copiado al portapapeles."
    )


def obtener_servicios_aws():
    return sorted(SERVICIOS_AWS.keys())


def seleccionar_servicio_aws():

    servicios = obtener_servicios_aws()

    if not servicios:
        return None, None

    resultado = {
        "nombre": None,
        "codigo": None
    }

    ventana = tk.Toplevel(root)

    ventana.title("Seleccionar Servicio AWS")
    ventana.geometry("800x600")

    tk.Label(
        ventana,
        text="Buscar servicio AWS:"
    ).pack(
        pady=5
    )

    filtro = tk.Entry(
        ventana,
        width=60
    )

    filtro.pack(
        fill="x",
        padx=10
    )

    lista = tk.Listbox(
        ventana,
        width=100,
        height=25
    )

    lista.pack(
        fill="both",
        expand=True,
        padx=10,
        pady=10
    )

    visibles = []

    def actualizar_lista(*args):

        texto = filtro.get().lower()

        lista.delete(
            0,
            tk.END
        )

        visibles.clear()

        for servicio in servicios:

            if texto in servicio.lower():

                visibles.append(servicio)

                lista.insert(
                    tk.END,
                    servicio
                )

    filtro.bind(
        "<KeyRelease>",
        actualizar_lista
    )

    actualizar_lista()

    def seleccionar():

        seleccion = lista.curselection()

        if not seleccion:
            return

        servicio = visibles[
            seleccion[0]
        ]

        resultado["nombre"] = servicio
        resultado["codigo"] = SERVICIOS_AWS[servicio]

        ventana.destroy()

    tk.Button(
        ventana,
        text="Seleccionar",
        command=seleccionar
    ).pack(
        pady=10
    )

    ventana.grab_set()

    root.wait_window(ventana)

    return (
        resultado["nombre"],
        resultado["codigo"]
    )


def generar_comando_aws_support_cli():

    workloads = {
        "1": "INTEROPERABILIDAD",
        "2": "SVP (Sucursal Virtual Personas)",
        "3": "SUPER APP (MI BANCOLOMBIA)",
        "4": "SVN (Sucursal Virtual Negocios)",
        "5": "OTRO"
    }

    opcion = simpledialog.askstring(
        "Workload",
        (
            "Seleccione el workload:\n\n"
            "1) INTEROPERABILIDAD\n"
            "2) SVP\n"
            "3) SUPER APP\n"
            "4) SVN\n"
            "5) OTRO"
        ),
        parent=root
    )

    if not opcion:
        return

    opcion = opcion.strip()

    if opcion not in workloads:

        messagebox.showwarning(
            "Aviso",
            "Opción inválida."
        )

        return

    if opcion == "5":

        workload = simpledialog.askstring(
            "Workload",
            "Ingrese el nombre del workload:",
            parent=root
        )

        if not workload:
            return

    else:

        workload = workloads[opcion]

    subject = simpledialog.askstring(
        "Asunto",
        "Ingrese el asunto del caso:",
        parent=root
    )

    if not subject:
        return

    descripcion = simpledialog.askstring(
        "Descripción",
        "Describa la afectación:",
        initialvalue="Afectación en curso",
        parent=root
    )

    if not descripcion:
        descripcion = "Afectación en curso"

    teams_url = simpledialog.askstring(
        "Teams",
        "Pegue la URL de Teams (opcional):",
        parent=root
    ) or ""

    service_name, service_code = seleccionar_servicio_aws()

    if not service_code:
        return

    SEVERIDADES = {
        "1": "low",
        "2": "normal",
        "3": "high",
        "4": "urgent",
        "5": "critical"
    }
    
    opcion_severidad = simpledialog.askstring(
        "Severidad",
        (
            "Seleccione la severidad:\n\n"
            "1) low\n"
            "2) normal\n"
            "3) high\n"
            "4) urgent\n"
            "5) critical"
        ),
        parent=root
    )
    
    if not opcion_severidad:
        severidad = "high"
    else:
        severidad = SEVERIDADES.get(
            opcion_severidad.strip(),
            "high"
        )

    cc_emails = CC_EMAILS_PREDEFINIDOS.copy()

    agregar = messagebox.askyesno(
        "Correos adicionales",
        "¿Desea agregar correos adicionales?"
    )

    if agregar:

        extra = simpledialog.askstring(
            "Correos",
            "Ingrese correos separados por ;"
        )

        if extra:

            cc_emails.extend([
                mail.strip()
                for mail in extra.split(";")
                if mail.strip()
            ])

    cc_line = ""

    if cc_emails:

        cc_joined = " ".join(
            f'"{mail}"'
            for mail in cc_emails
        )

        cc_line = (
            f"    --cc-email-addresses {cc_joined} \\\n"
        )

    body = (
        f"Afectación en curso\n\n"
        f"=========================================\n\n"
        f"WORKLOAD\n\n"
        f"{workload}\n\n"
        f"SERVICIO AWS\n\n"
        f"{service_name}\n\n"
        f"SEVERIDAD\n\n"
        f"{severidad}\n\n"
        f"DESCRIPCIÓN\n\n"
        f"{descripcion}\n\n"
        f"PUENTE DE COMUNICACIÓN\n\n"
        f"{teams_url if teams_url else 'No suministrado'}\n\n"
        f"PREFERENCIA DE CONTACTO\n\n"
        f"Chat en Español\n\n"
        f"=========================================\n\n"
        f"Solicitamos apoyo del equipo AWS Enterprise Support."
    )
    comando = f"""# ==========================================
# AWS ENTERPRISE SUPPORT
# ==========================================

SERVICE_CODE="{service_code}"
CATEGORY_CODE="other"
SEVERITY="{severidad}"
REGION="us-east-1"

SUBJECT="{subject}"

BODY=$(cat <<'EOF'
{body}
EOF
)

CASE_ID=$(
aws support create-case \\
    --subject "$SUBJECT" \\
    --service-code "$SERVICE_CODE" \\
    --category-code "$CATEGORY_CODE" \\
    --severity-code "$SEVERITY" \\
    --issue-type technical \\
    --communication-body "$BODY" \\
{cc_line}    --region "$REGION" \\
    --output json \\
    --query 'caseId' \\
    --no-cli-pager | tr -d '"'
)

if [ -z "$CASE_ID" ] || [ "$CASE_ID" = "null" ]; then
    echo "❌ Error al crear caso"
    exit 1
fi

DISPLAY_ID=$(
aws support describe-cases \\
    --case-id-list "$CASE_ID" \\
    --include-resolved-cases \\
    --region "$REGION" \\
    --query 'cases[0].displayId' \\
    --output text \\
    --no-cli-pager
)

echo ""
echo "========================================================"
echo "✅ CASO CREADO CORRECTAMENTE"
echo "========================================================"
echo ""
echo "caseId    : $CASE_ID"
echo "displayId : $DISPLAY_ID"
echo "servicio  : {service_name}"
echo "severidad : {severidad}"
"""

    mostrar_comando(
        comando,
        "AWS Enterprise Support"
    )   
    
root = tk.Tk()
root.withdraw()

generar_comando_aws_support_cli()

root.mainloop()
