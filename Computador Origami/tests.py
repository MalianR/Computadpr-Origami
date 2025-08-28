# tests.py
import unittest
from pleat import Pleat
from gadget import Gadget
from network import Network

class TestGadgets(unittest.TestCase):
    def test_and_gadget(self):
        a, b, out = Pleat("a"), Pleat("b"), Pleat("out")
        g = Gadget("g1", "AND", [a, b], [out])
        for va in [True, False]:
            for vb in [True, False]:
                a.set_value(va)
                b.set_value(vb)
                g.evaluate()
                self.assertEqual(out.get_value(), va and vb)

    def test_or_gadget(self):
        a, b, out = Pleat("a"), Pleat("b"), Pleat("out")
        g = Gadget("g1", "OR", [a, b], [out])
        for va in [True, False]:
            for vb in [True, False]:
                a.set_value(va)
                b.set_value(vb)
                g.evaluate()
                self.assertEqual(out.get_value(), va or vb)

    def test_not_gadget(self):
        a, out = Pleat("a"), Pleat("out")
        g = Gadget("g1", "NOT", [a], [out])
        for va in [True, False]:
            a.set_value(va)
            g.evaluate()
            self.assertEqual(out.get_value(), not va)

    def test_nand_gadget(self):
        a, b, out = Pleat("a"), Pleat("b"), Pleat("out")
        g = Gadget("g1", "NAND", [a, b], [out])
        for va in [True, False]:
            for vb in [True, False]:
                a.set_value(va)
                b.set_value(vb)
                g.evaluate()
                self.assertEqual(out.get_value(), not (va and vb))

    def test_none_propagation(self):
        a, b, out = Pleat("a"), Pleat("b"), Pleat("out")
        g = Gadget("g1", "AND", [a, b], [out])
        a.set_value(None)
        b.set_value(True)
        g.evaluate()
        self.assertIsNone(out.get_value())
        a.set_value(True)
        b.set_value(None)
        g.evaluate()
        self.assertIsNone(out.get_value())
        a.set_value(None)
        b.set_value(None)
        g.evaluate()
        self.assertIsNone(out.get_value())

    def test_invalid_gadget_type(self):
        a, b, out = Pleat("a"), Pleat("b"), Pleat("out")
        with self.assertRaises(ValueError):
            Gadget("g1", "XOR", [a, b], [out])

    def test_invalid_arity(self):
        a, b, out = Pleat("a"), Pleat("b"), Pleat("out")
        with self.assertRaises(ValueError):
            Gadget("g1", "AND", [a], [out])
        with self.assertRaises(ValueError):
            Gadget("g1", "NOT", [a, b], [out])
        with self.assertRaises(ValueError):
            Gadget("g1", "NOT", [a], [out, b])

    def test_invalid_pleat_value(self):
        a = Pleat("a")
        with self.assertRaises(ValueError):
            a.set_value("invalid")

class TestNetwork(unittest.TestCase):
    def test_half_adder(self):
        # Construcción manual del half-adder
        net = Network("half_adder")
        a, b = Pleat("a"), Pleat("b")
        sum_p, carry_p = Pleat("sum"), Pleat("carry")
        n1, n2, n3 = Pleat("n1"), Pleat("n2"), Pleat("n3")
        for p in [a, b, sum_p, carry_p, n1, n2, n3]:
            net.add_pleat(p)
        g1 = Gadget("g1", "AND", [a, b], [carry_p])
        g2 = Gadget("g2", "NAND", [a, b], [n1])
        g3 = Gadget("g3", "AND", [a, n1], [n2])
        g4 = Gadget("g4", "AND", [b, n1], [n3])
        g5 = Gadget("g5", "OR", [n2, n3], [sum_p])
        for g in [g1, g2, g3, g4, g5]:
            net.add_gadget(g)
        # Tabla de verdad
        expected = [
            # a, b, sum, carry
            (False, False, False, False),
            (False, True,  True,  False),
            (True,  False, True,  False),
            (True,  True,  False, True),
        ]
        for va, vb, vsum, vcarry in expected:
            net.reset()
            net.set_inputs({"a": va, "b": vb})
            net.run()
            self.assertEqual(net.get_pleat("sum").get_value(), vsum)
            self.assertEqual(net.get_pleat("carry").get_value(), vcarry)

    def test_cycle_detection(self):
        net = Network("cycle_test")
        a, b = Pleat("a"), Pleat("b")
        out = Pleat("out")
        net.add_pleat(a)
        net.add_pleat(b)
        net.add_pleat(out)
        g1 = Gadget("g1", "AND", [a, b], [out])
        g2 = Gadget("g2", "NOT", [out], [a])  # Crea un ciclo
        net.add_gadget(g1)
        net.add_gadget(g2)
        with self.assertRaises(RuntimeError):
            net.run()

    def test_large_network_stress(self):
        # Red de 100 gadgets en cadena (AND)
        net = Network("stress")
        pleats = [Pleat(f"p{i}") for i in range(101)]
        for p in pleats:
            net.add_pleat(p)
        gadgets = []
        for i in range(100):
            g = Gadget(f"g{i}", "AND", [pleats[i], pleats[i+1]], [pleats[i+1]])
            net.add_gadget(g)
        pleats[0].set_value(True)
        for i in range(1, 101):
            pleats[i].set_value(True)
        net.run(max_steps=5)
        # Todos los pleats deben ser True
        for p in pleats:
            self.assertTrue(p.get_value())

    def test_propagation_stability(self):
        # Red simple, debe estabilizarse en una pasada
        net = Network("stable")
        a, b, out = Pleat("a"), Pleat("b"), Pleat("out")
        net.add_pleat(a)
        net.add_pleat(b)
        net.add_pleat(out)
        g = Gadget("g1", "AND", [a, b], [out])
        net.add_gadget(g)
        net.set_inputs({"a": True, "b": False})
        net.run(max_steps=3)
        self.assertEqual(out.get_value(), False)

if __name__ == "__main__":
    unittest.main()
