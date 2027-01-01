import Mathlib.Data.Real.Basic
import Mathlib.Logic.Relation
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

namespace DenseCover.Switch

/-- Sign after scaling the support difference by 128 times the slot count. -/
theorem signs (α y e₁ e₂ g₁ g₂ : ℝ) (ha : 0 < α) (hy : α ≤ y)
    (hz : y ≤ 3*α/2) (ht : 0 ≤ e₁) (ht' : e₂ < α)
    (hs : g₁ ≤ α/2) (hl : 16*α ≤ g₂) :
    0 < e₁ + y - g₁ ∧ e₂ + y - g₂ < 0 := by
  constructor <;> linarith

/-- Interior tie for the finite fixture with a fixed tail.
    The general proof allows the tail to vary continuously. -/
theorem tie (a b x y : ℝ) (hb : 0 < b) (hx : 0 < a-b*x)
    (hy : a-b*y < 0) :
    ∃ z, x < z ∧ z < y ∧ a-b*z = 0 := by
  refine ⟨a/b, (lt_div_iff₀ hb).2 (by linarith), (div_lt_iff₀ hb).2
    (by linarith), ?_⟩
  rw [mul_div_cancel₀ _ hb.ne', sub_self]

theorem restore (prev da db : ℝ) :
    let flow := prev - (da+db)
    db + (-db-flow) + flow = 0 ∧ prev + (-db-flow) = da := by
  dsimp
  constructor <;> ring

/-- The two restrictions are constant on their respective parts of the
    maximizing face. Connectivity yields an actual crossing, allowing ties. -/
theorem crossing {V W : Type} (edge : V → V → Prop) (val : V → W)
    (a b : W) (ne : a ≠ b) (parts : ∀ x, val x = a ∨ val x = b)
    (s t : V) (hs : val s = a) (ht : val t = b)
    (path : Relation.ReflTransGen edge s t) :
    ∃ x y, edge x y ∧ val x = a ∧ val y = b := by
  by_contra missing
  have all_a : val t = a := by
    clear ht
    induction path with
    | refl => exact hs
    | @tail x y _ e ih =>
      rcases parts y with yes|no
      · exact yes
      · exact (missing ⟨x, y, e, ih, no⟩).elim
  exact ne (all_a.symm.trans ht)

/-- For levels that are pairwise distinct, fixing off-pivot positions in
    a space with unique pivot completion leaves at most one permutation. -/
theorem unique_order {I : Type} (d : I → ℝ) (hd : Function.Injective d)
    (member : (I → ℝ) → Prop) (off : I → Prop)
    (unique : ∀ f g, member f → member g → (∀ i, off i → f i = g i) → f = g)
    (u v : Equiv.Perm I) (hu : member (d ∘ u)) (hv : member (d ∘ v))
    (same : ∀ i, off i → u i = v i) : u = v := by
  have h := unique _ _ hu hv (fun i hi => congrArg d (same i hi))
  exact Equiv.ext (fun i => hd (congrFun h i))

#print axioms signs
#print axioms tie
#print axioms restore
#print axioms crossing
#print axioms unique_order

end DenseCover.Switch
