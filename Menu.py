import sys
import os
from PyQt5.QtCore import Qt, QProcess
from PyQt5.QtWidgets import (
    QApplication,
    QGridLayout,
    QLabel,
    QMainWindow,
    QMessageBox,
    QPushButton,
    QWidget,
)

MAIN_SCRIPT = "main.py"
MUNICIPIO_DEFAULT = "MEDELLIN"

# -------------------------------------------------------------
# 🔧 CONFIGURACIÓN INICIAL
# -------------------------------------------------------------

# Asegura codificación UTF-8 para emojis en Windows
if sys.platform.startswith('win'):
    reconfigure = getattr(sys.stdout, "reconfigure", None)
    if reconfigure is not None:
        reconfigure(encoding="utf-8")

# Asegura que el programa se ejecute desde la carpeta del proyecto
os.chdir(os.path.dirname(os.path.abspath(__file__)))

# -------------------------------------------------------------
# 🚀 FUNCIÓN PARA EJECUTAR COMANDOS
# -------------------------------------------------------------
def ejecutar_comando(comando: list[str], descripcion: str, menu):
    """
    Ejecuta un comando mediante QProcess y reporta su resultado real.
    """
    if (menu.proceso_activo is not None
            and menu.proceso_activo.state() != QProcess.ProcessState.NotRunning):
        QMessageBox.warning(menu, "Proceso en ejecución",
                            "Espere a que termine la operación actual.")
        return

    proceso = QProcess(menu)
    proceso.setWorkingDirectory(os.getcwd())
    proceso.setProcessChannelMode(QProcess.ProcessChannelMode.MergedChannels)
    proceso.finished.connect(
        lambda codigo, estado: menu.finalizar_proceso(
            proceso, codigo, descripcion, estado
        )
    )

    menu.proceso_activo = proceso
    menu.estado.setText(f"Ejecutando: {descripcion}")
    proceso.start(sys.executable, comando)

    if not proceso.waitForStarted(3000):
        error = proceso.errorString()
        menu.proceso_activo = None
        QMessageBox.critical(menu, "Error",
                             f"❌ No se pudo iniciar:\n{descripcion}\n\n{error}")


# -------------------------------------------------------------
# 🧭 CLASE PRINCIPAL DEL MENÚ
# -------------------------------------------------------------
class Menu(QMainWindow):
    def __init__(self):
        super().__init__()

        self.setWindowTitle("📊 TABLERO DIGITAL - Análisis Aguacate")
        self.setFixedSize(700, 450)

        layout = QGridLayout()
        layout.setSpacing(12)
        layout.setContentsMargins(20, 20, 20, 20)

        # -------------------------------------------------------------
        # 🎨 ESTILOS
        # -------------------------------------------------------------
        self.setStyleSheet("""
            QMainWindow { background-color: #E8EEF7; }
            QLabel#titulo { font-size: 20px; font-weight: bold; color: #1A3C6E; }
            QLabel#subtitulo { font-size: 13px; color: #4A6F8A; }
            QPushButton {
                background-color: #2E6DA4;
                color: white;
                font-size: 14px;
                border-radius: 8px;
                padding: 12px;
                font-weight: 500;
            }
            QPushButton:hover { background-color: #1E4F7A; }
            QPushButton:pressed { background-color: #143558; }
            QPushButton#peligro {
                background-color: #D64545;
            }
            QPushButton#peligro:hover { background-color: #B03030; }
            QPushButton#peligro:pressed { background-color: #8C2424; }
            QPushButton#exito {
                background-color: #2D8A4E;
            }
            QPushButton#exito:hover { background-color: #226B3A; }
            QPushButton#exito:pressed { background-color: #1A522D; }
        """)

        # -------------------------------------------------------------
        # 🏷️ HEADER
        # -------------------------------------------------------------
        titulo = QLabel("📊 ANÁLISIS DE DATOS - AGUACATE")
        titulo.setObjectName("titulo")
        titulo.setAlignment(Qt.AlignmentFlag.AlignCenter)
        layout.addWidget(titulo, 0, 0, 1, 3)

        subtitulo = QLabel("Pipeline modular: Cargar → Limpiar → Analizar → Visualizar → Reportar")
        subtitulo.setObjectName("subtitulo")
        subtitulo.setAlignment(Qt.AlignmentFlag.AlignCenter)
        subtitulo.setWordWrap(True)
        layout.addWidget(subtitulo, 1, 0, 1, 3)

        self.proceso_activo = None
        self.estado = QLabel("Listo")
        self.estado.setObjectName("subtitulo")
        self.estado.setAlignment(Qt.AlignmentFlag.AlignCenter)
        layout.addWidget(self.estado, 8, 0, 1, 3)

        # -------------------------------------------------------------
        # 🧩 BOTONES PRINCIPALES (Pipeline completo)
        # -------------------------------------------------------------
        btn_pipeline = QPushButton("🚀 EJECUTAR PIPELINE COMPLETO")
        btn_pipeline.setFixedHeight(55)
        btn_pipeline.setObjectName("exito")
        btn_pipeline.clicked.connect(lambda: ejecutar_comando(
            [MAIN_SCRIPT], "Pipeline completo end-to-end", self
        ))
        layout.addWidget(btn_pipeline, 2, 0, 1, 3)

        # -------------------------------------------------------------
        # 📋 BOTONES POR PASOS INDIVIDUALES
        # -------------------------------------------------------------
        pasos = [
            ("📥 1. Cargar y Explorar", [MAIN_SCRIPT, "--paso", "cargar"]),
            ("🧹 2. Limpiar Datos", [MAIN_SCRIPT, "--paso", "limpiar"]),
            ("❌ 3. Eliminar Campos", [MAIN_SCRIPT, "--paso", "eliminar-campos"]),
            ("🔃 4. Ordenar por Departamento", [MAIN_SCRIPT, "--paso", "ordenar"]),
            ("🔍 5. Consultar Municipio", [MAIN_SCRIPT, "--paso", "consultar", "--municipio", MUNICIPIO_DEFAULT]),
            ("📊 6. Agrupar y Contar", [MAIN_SCRIPT, "--paso", "agrupar"]),
            ("📈 7. Generar Gráfico", [MAIN_SCRIPT, "--paso", "visualizar"]),
            ("📄 8. Generar Reportes PDF", [MAIN_SCRIPT, "--paso", "reportar"]),
        ]

        fila = 3
        for i, (texto, comando) in enumerate(pasos):
            btn = QPushButton(texto)
            btn.setFixedHeight(45)
            def ejecutar_paso(c: list[str] = comando, t: str = texto) -> None:
                ejecutar_comando(c, t, self)

            btn.clicked.connect(ejecutar_paso)
            layout.addWidget(btn, fila + i // 2, i % 2)

        # -------------------------------------------------------------
        # 🔴 BOTÓN SALIR
        # -------------------------------------------------------------
        btn_salir = QPushButton("Salir")
        btn_salir.setObjectName("peligro")
        btn_salir.setFixedHeight(45)
        btn_salir.clicked.connect(self.cerrar)
        layout.addWidget(btn_salir, fila + 4, 0, 1, 3)

        # -------------------------------------------------------------
        # 🧱 CONTENEDOR
        # -------------------------------------------------------------
        contenedor = QWidget()
        contenedor.setLayout(layout)
        self.setCentralWidget(contenedor)

    def finalizar_proceso(
        self,
        proceso: QProcess,
        codigo: int,
        descripcion: str,
        estado: QProcess.ExitStatus,
    ) -> None:
        """Muestra el resultado real al finalizar cada operación."""
        salida = bytes(proceso.readAllStandardOutput()).decode(
            "utf-8", errors="replace"
        ).strip()
        self.proceso_activo = None

        if codigo == 0 and estado == QProcess.ExitStatus.NormalExit:
            self.estado.setText(f"Completado: {descripcion}")
            QMessageBox.information(
                self,
                "Operación completada",
                f"✅ {descripcion}\n\nLa operación finalizó correctamente.",
            )
        else:
            detalle = f"\n\nSalida:\n{salida[-1200:]}" if salida else ""
            self.estado.setText(f"Error: {descripcion}")
            QMessageBox.critical(
                self,
                "Error en la operación",
                f"❌ {descripcion} terminó con código {codigo}.{detalle}",
            )

    def cerrar(self) -> None:
        """Cierra la ventana desde la señal del botón Salir."""
        if (self.proceso_activo is not None
                and self.proceso_activo.state() != QProcess.ProcessState.NotRunning):
            respuesta = QMessageBox.question(
                self,
                "Proceso en ejecución",
                "Hay una operación en ejecución. ¿Desea detenerla y salir?",
                QMessageBox.Yes | QMessageBox.No,
                QMessageBox.No,
            )
            if respuesta != QMessageBox.Yes:
                return
            self.proceso_activo.kill()
        self.close()


# -------------------------------------------------------------
# 🏁 PUNTO DE ENTRADA
# -------------------------------------------------------------
if __name__ == "__main__":
    app = QApplication(sys.argv)
    app.setStyle("Fusion")  # Estilo más consistente cross-platform
    ventana = Menu()
    ventana.show()
    sys.exit(app.exec_())