import Mathlib.Data.Fintype.Pi
import Mathlib.Data.Fintype.Card
import Mathlib.Data.Fintype.BigOperators

namespace MaskQuery

/-- A deterministic adaptive bit protocol, with arbitrary leaf outputs. -/
inductive Tree (X : Type*) where
  | leaf (out : Bool)
  | ask (q : X → Bool) (yes no : Tree X)

namespace Tree
variable {X : Type*}

def run (x : X) : Tree X → Bool
  | leaf b => b
  | ask q yes no => if q x then run x yes else run x no

def path (x : X) : Tree X → List (X → Bool)
  | leaf _ => []
  | ask q yes no => q :: (if q x then path x yes else path x no)

theorem same {x y : X} (p : Tree X)
    (h : ∀ q ∈ path x p, q y = q x) : run y p = run x p := by
  induction p with
  | leaf _ => rfl
  | ask q yes no iy ineg =>
    rw [path, List.forall_mem_cons] at h
    rw [run, run, h.1]
    cases e : q x
    · exact ineg (by simpa [e] using h.2)
    · exact iy (by simpa [e] using h.2)

end Tree

variable {I : Type*}
def zero (I : Type*) : I → Bool := fun _ => false
def add (x y : I → Bool) : I → Bool := fun i => x i ^^ y i

/-- The tested slice has independent switches. It suffices that the path on
the empty mask uses affine bits, even if other queries are unrestricted. -/
theorem empty_path_bound [Fintype I] (p : Tree (I → Bool))
    (separate : ∀ x, Tree.run x p = Tree.run (zero I) p → x = zero I)
    (affine : ∀ q ∈ Tree.path (zero I) p, ∀ x y,
      q (add x y) = ((q x ^^ q y) ^^ q (zero I))) :
    Fintype.card I ≤ (Tree.path (zero I) p).length := by
  classical
  let qs := Tree.path (zero I) p
  let view : (I → Bool) → Fin qs.length → Bool := fun x i => qs.get i x
  have inj : Function.Injective view := by
    intro x y e
    have eq : add x y = zero I := by
      apply separate
      apply Tree.same
      intro q hq
      obtain ⟨i, rfl⟩ := List.mem_iff_get.mp hq
      have h : qs.get i x = qs.get i y := congrFun e i
      rw [affine _ (qs.get_mem i), h, Bool.xor_self, Bool.false_xor]
    funext i
    have hi : (x i ^^ y i) = false := congrFun eq i
    exact (by decide : ∀ a b : Bool, (a ^^ b) = false → a = b) _ _ hi
  have size := Fintype.card_le_of_injective view inj
  simp only [Fintype.card_fun, Fintype.card_fin, Fintype.card_bool] at size
  exact le_of_not_gt fun h => not_lt_of_ge size (Nat.pow_lt_pow_right (by decide : 1 < 2) h)

#print axioms Tree.same
#print axioms empty_path_bound
end MaskQuery
