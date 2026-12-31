import Mathlib.LinearAlgebra.FiniteDimensional.Basic
import Mathlib.Tactic.Abel

/- Equality of the two tests for *every* additive subgroup. In the
analysis of a wire, delete forced comparisons and unroll sums and
undecided comparisons. No unrolled tree is charged as a circuit. -/
namespace FrozenRows

variable {V : Type*} [AddCommGroup V]

inductive Shape (V : Type*) where
  | point (x : V)
  | plus (a b : Shape V)
  | join (a b : Shape V)

namespace Shape
def base : Shape V → V
  | point x => x
  | plus a b => a.base + b.base
  | join _ b => b.base

def has : Shape V → V → Prop
  | point v, x => x = v
  | plus a b, z => ∃ x y, a.has x ∧ b.has y ∧ z = x+y
  | join a b, z => a.has z ∨ b.has z

def quiet (U : AddSubgroup V) : Shape V → Prop
  | point _ => True
  | plus a b => quiet U a ∧ quiet U b
  | join a b => quiet U a ∧ quiet U b ∧ a.base - b.base ∈ U

theorem has_base (a : Shape V) : a.has a.base := by
  induction a with
  | point v => exact rfl
  | plus a b ha hb => exact ⟨_, _, ha, hb, rfl⟩
  | join a b _ hb => exact Or.inr hb

theorem base_test (U : AddSubgroup V) (a : Shape V) :
    quiet U a ↔ ∀ x, a.has x → x - a.base ∈ U := by
  induction a with
  | point v =>
    simp [quiet, base, has, U.zero_mem]
  | plus a b ha hb =>
    rw [quiet, ha, hb]
    constructor
    · rintro ⟨p,q⟩ z ⟨x,y,hx,hy,rfl⟩
      have e : x + y - (a.plus b).base = (x - a.base) + (y - b.base) := by
        rw [base]; abel
      rw [e]
      exact U.add_mem (p _ hx) (q _ hy)
    · intro h
      constructor
      · intro x hx
        have p := h (x+b.base) ⟨_,_,hx,b.has_base,rfl⟩
        simpa only [base, add_sub_add_right_eq_sub] using p
      · intro y hy
        have p := h (a.base+y) ⟨_,_,a.has_base,hy,rfl⟩
        simpa only [base, add_sub_add_left_eq_sub] using p
  | join a b ha hb =>
    rw [quiet, ha, hb]
    constructor
    · rintro ⟨p,q,r⟩ x (hx | hx)
      · have e : x - (a.join b).base = (x-a.base)+(a.base-b.base) := by rw [base]; abel
        rw [e]
        exact U.add_mem (p x hx) r
      · exact q _ hx
    · intro h
      have gap : a.base - b.base ∈ U := h _ (Or.inl a.has_base)
      refine ⟨?_,fun y hy => h y (Or.inr hy),gap⟩
      intro x hx
      have p : x - b.base ∈ U := h _ (Or.inl hx)
      simpa only [sub_sub_sub_cancel_right] using U.sub_mem p gap

/-- All frozen rows lie in U exactly when all differences of possible
terms do. This includes nonvertices and repeated leaves. -/
theorem row_test (U : AddSubgroup V) (a : Shape V) :
    quiet U a ↔ ∀ x y, a.has x → a.has y → x-y ∈ U := by
  rw [base_test]
  constructor
  · intro h x y hx hy
    simpa only [sub_sub_sub_cancel_right] using U.sub_mem (h _ hx) (h _ hy)
  · exact fun h x hx => h x _ hx a.has_base

end Shape

/-- At a full-rank accepted center every trial row vanishes, also
when the subspace comes from a much larger tied list. -/
theorem tight_rank {E : Type*} [AddCommGroup E] [Module ℚ E] [FiniteDimensional ℚ E]
    (W F : Submodule ℚ E) (ev : E →ₗ[ℚ] ℚ)
    (inc : W ≤ F) (budget : Module.finrank ℚ F ≤ Module.finrank ℚ W)
    (tied : ∀ x ∈ W, ev x = 0) : ∀ x ∈ F, ev x = 0 := by
  rw [← Submodule.eq_of_le_of_finrank_le inc budget]
  exact tied

#print axioms Shape.row_test
#print axioms tight_rank
end FrozenRows
