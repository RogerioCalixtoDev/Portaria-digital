import tempfile
import unittest
from pathlib import Path
from encomendas import cadastrar, consultar, listar, confirmar_retirada, divergencia


class TestEncomendas(unittest.TestCase):
    def setUp(self):
        self.pasta = tempfile.TemporaryDirectory()
        self.addCleanup(self.pasta.cleanup)
        self.arquivo = Path(self.pasta.name) / 'encomendas.json'

    def test_cadastro_consulta_e_persistencia(self):
        registro = cadastrar('Morador teste', '101', 'Teste', 3, 2, self.arquivo)
        self.assertEqual(registro['id'], 1)
        self.assertEqual(consultar('101', self.arquivo), [registro])
        self.assertEqual(listar(self.arquivo), [registro])
        self.assertIn('Faltam 1', divergencia(registro))
        outro = cadastrar('Outro teste', '102', 'Teste', None, 1, self.arquivo)
        self.assertEqual(outro['id'], 2)
        self.assertEqual(divergencia(outro), 'Não informada')

    def test_retirada(self):
        cadastrar('Teste', '101', 'Teste', 2, 2, self.arquivo)
        registro = confirmar_retirada(1, 'Morador teste', self.arquivo)
        self.assertEqual(registro['status'], 'Retirada')
        self.assertIsNotNone(registro['retirada'])
        self.assertEqual(listar(self.arquivo)[0], registro)
        with self.assertRaises(ValueError):
            confirmar_retirada(1, 'Teste', self.arquivo)

    def test_validacao(self):
        with self.assertRaises(ValueError):
            cadastrar('', '101', 'Teste', 2, 2, self.arquivo)
        with self.assertRaises(ValueError):
            cadastrar('Teste', '101', 'Teste', 2, 0, self.arquivo)
        with self.assertRaises(ValueError):
            confirmar_retirada(999, 'Teste', self.arquivo)


if __name__ == '__main__':
    unittest.main()
