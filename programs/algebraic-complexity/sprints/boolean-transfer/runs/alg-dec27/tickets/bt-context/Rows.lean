import Mathlib.Algebra.Field.ZMod
import Mathlib.LinearAlgebra.Dimension.Constructions
import Mathlib.LinearAlgebra.LinearIndependent.Lemmas
import Mathlib.LinearAlgebra.Finsupp.LinearCombination

/- Local obligations in proof.md. A is the assignment set, X the remaining cube.
A port is an actual assignment. Once the ports are fixed, a read uses only
a subset of their outputs. Nat subtraction charges zero for an empty sum. -/
namespace ContextRows

abbrev F := ZMod 2

variable {A X I : Type}

def Covers (v : A → X → F) (port : I → A) : Prop :=
  ∀ a, ∃ used : Finset I, ∀ x, (∑ i ∈ used, v (port i) x) = v a x

theorem actualRows [Finite A] (v : A → X → F) :
    ∃ (J : Type) (_ : Fintype J) (port : J → A),
      Fintype.card J = Module.finrank F (Submodule.span F (Set.range v)) ∧
      LinearIndependent F (v ∘ port) ∧ Covers v port := by
  classical
  obtain ⟨J, port, hj, hs, hli⟩ := exists_linearIndependent' F v
  letI := Finite.of_injective port hj
  letI := Fintype.ofFinite J
  refine ⟨J, inferInstance, port, ?_, hli, ?_⟩
  · rw [← hs, finrank_span_eq_card hli]
  intro a
  have hv : v a ∈ Submodule.span F (Set.range (v ∘ port)) := by
    rw [hs]
    exact Submodule.subset_span (Set.mem_range_self a)
  obtain ⟨c, hc⟩ := (Submodule.mem_span_range_iff_exists_fun F).mp hv
  refine ⟨Finset.univ.filter (fun j => c j = 1), ?_⟩
  intro x
  rw [Finset.sum_filter, ← hc, Finset.sum_apply]
  refine Finset.sum_congr rfl ?_
  intro i _
  have bit : ∀ b : F, b = 0 ∨ b = 1 := by decide
  rcases bit (c i) with h | h <;> simp [h]

def branch (v : A → Bool → X → F) (ab : A × Bool) : X → F :=
  v ab.1 ab.2

def bit : Bool → F
  | false => 0
  | true => 1

/-- The same successor ports serve both branches of every parent row. -/
theorem split [Fintype I] (v : A → Bool → X → F) (port : I → A × Bool)
    (h : Covers (branch v) port) (a : A) :
    ∃ lo hi : Finset I,
      (lo.card - 1) + (hi.card - 1) + 3 ≤ 2 * (Fintype.card I - 1) + 3 ∧
      ∀ b x,
        let u := ∑ i ∈ lo, branch v (port i) x
        let w := ∑ i ∈ hi, branch v (port i) x
        u + bit b * (u + w) = v a b x := by
  obtain ⟨lo, hl⟩ := h (a, false)
  obtain ⟨hi, hh⟩ := h (a, true)
  refine ⟨lo, hi, ?_, ?_⟩
  · have := Finset.card_le_univ lo
    have := Finset.card_le_univ hi
    omega
  intro b x
  dsimp only
  rw [hl, hh]
  have cancel : ∀ u w : F, u + (u + w) = w := by decide
  cases b <;> simp [branch, bit, cancel]

/-- Each chosen parent row reads the projected assignments. For a product,
X and Y represent disjoint remaining inputs. For addition we can also
evaluate the equality on correlated inputs. -/
theorem join {B Y J : Type} [Fintype I] [Fintype J]
    (v : A → X → F) (w : B → Y → F) (p : I → A) (q : J → B)
    (hv : Covers v p) (hw : Covers w q) (a : A) (b : B) (op : F → F → F) :
    ∃ left : Finset I, ∃ right : Finset J,
      (left.card - 1) + (right.card - 1) + 1 ≤
        (Fintype.card I - 1) + (Fintype.card J - 1) + 1 ∧
      ∀ x y, op (∑ i ∈ left, v (p i) x) (∑ j ∈ right, w (q j) y) =
        op (v a x) (w b y) := by
  obtain ⟨left, hl⟩ := hv a
  obtain ⟨right, hr⟩ := hw b
  refine ⟨left, right, ?_, ?_⟩
  · have := Finset.card_le_univ left
    have := Finset.card_le_univ right
    omega
  intro x y
  rw [hl, hr]

#print axioms actualRows
#print axioms split
#print axioms join

end ContextRows
