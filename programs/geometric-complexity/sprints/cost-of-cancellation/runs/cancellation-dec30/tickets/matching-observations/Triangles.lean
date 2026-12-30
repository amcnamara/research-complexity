import Std

namespace TrianglePrices

/-- Bits on the three sides mean coverage by an internal edge.
The three bits of e select internal edges 12, 23, 31. -/
def fills (a b c : Bool) (e : Bool × Bool × Bool) : Bool :=
  let (p,q,r) := e
  (p.toNat + r.toNat == a.toNat) &&
  (p.toNat + q.toNat == b.toNat) &&
  (q.toNat + r.toNat == c.toNat)

def edges (a b c : Bool) := (a && b, b && c, c && a)

theorem triangle : ∀ a b c i j k : Bool,
    fills a b c (i,j,k) = true ↔
    c = xor a b ∧ (i,j,k) = edges a b c := by decide

/-- Shared connectors identify the two x corners and each pair of
a and b corners. The parity outlet is h. -/
def valid (x s t a b h : Bool) : Bool :=
  (a == xor s x) && (b == xor t x) && (h == xor a b)

theorem patch : ∀ x s t a b h : Bool,
    valid x s t a b h = true ↔
    (a,b,h) = (xor s x, xor t x, xor s t) ∧
    (edges s x a).1 = (x && s) ∧ (edges t x b).1 = (x && t) := by decide

/-- In the generator's order within one block, including both edges
of each boundary subdivision and all three edges of the x path. -/
def data (x s t : Bool) : List Bool :=
  let a := xor s x
  let b := xor t x
  let h := xor s t
  let tri := fun p q r =>
    let (i,j,k) := edges p q r
    [i,j,k]
  tri s x a ++ tri t x b ++ tri a b h ++
    [!a,!b,!x,x,!x,!s,s,!t,t,!h,h]

def sum4 (a b c d : List Bool) : List Nat :=
  List.zipWith (· + ·) (List.zipWith (fun i j => i.toNat + j.toNat) a b)
    (List.zipWith (fun i j => i.toNat + j.toNat) c d)

/-- Equal edge totals on the two parity classes obstruct x*s*t. -/
theorem trade :
    sum4 (data false false false) (data false true true)
      (data true false true) (data true true false) =
    sum4 (data true true true) (data true false false)
      (data false true false) (data false false true) := by decide

#print axioms triangle
#print axioms patch
#print axioms trade

end TrianglePrices
