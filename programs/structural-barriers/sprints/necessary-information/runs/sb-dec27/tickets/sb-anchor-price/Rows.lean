import Mathlib.Analysis.InnerProductSpace.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.NormNum

/-! A list of at most 37 row names, chosen before the receiving estimate.
Public choices below use a fixed witness of a nonempty set. -/
noncomputable section
namespace Anchor
open scoped RealInnerProductSpace
open Classical
variable {E I Y : Type*} [NormedAddCommGroup E] [InnerProductSpace ℝ E]

def predict (w a : E) : Bool := decide (0 ≤ ⟪w, a⟫)

theorem stable (H g a : E) (ha : ‖a‖ = 1) (hm : 13/80 ≤ |⟪H, a⟫|)
    (hg : ‖H - g‖ ≤ 1/200) : predict H a = predict g a := by
  have b := abs_real_inner_le_norm (H - g) a
  rw [inner_sub_left, ha, mul_one] at b
  obtain ⟨lo, hi⟩ := abs_le.mp (b.trans hg)
  unfold predict
  have same : 0 ≤ ⟪H, a⟫ ↔ 0 ≤ ⟪g, a⟫ := by
    rcases le_abs.mp hm with h | h <;> constructor <;> intro <;> linarith
  simp only [same]

def change (v a : E) : E := if predict v a then -a else a

theorem progress (v H a : E) (ha : ‖a‖ = 1) (hm : 13/80 ≤ |⟪H, a⟫|)
    (bad : predict v a ≠ predict H a) :
    ‖v + change v a‖^2 ≤ ‖v‖^2 + 1 ∧
    ⟪H, v⟫ + 13/80 ≤ ⟪H, v + change v a⟫ := by
  rw [norm_add_sq_real, inner_add_right]
  unfold change
  by_cases h : 0 ≤ ⟪v, a⟫
  · have neg : ⟪H, a⟫ < 0 := by
      by_contra! hf
      simp [predict, h, hf] at bad
    rw [abs_of_neg neg] at hm
    simp only [predict, decide_eq_true h, if_true, norm_neg, ha, inner_neg_right]
    constructor <;> linarith
  · have pos : 0 ≤ ⟪H, a⟫ := by
      by_contra hf
      simp [predict, h, hf] at bad
    rw [abs_of_nonneg pos] at hm
    simp only [predict, decide_eq_true_eq, if_neg h, ha]
    constructor <;> linarith

lemma impossible (H v : E) (h : ‖H‖ ≤ 1) (a : ‖v‖^2 ≤ 38)
    (b : 38 * (13/80) ≤ ⟪H, v⟫) : False := by
  have lo : 38 * (13/80) ≤ ‖v‖ := calc
    _ ≤ ⟪H, v⟫ := b
    _ ≤ |⟪H, v⟫| := le_abs_self _
    _ ≤ ‖H‖ * ‖v‖ := abs_real_inner_le_norm _ _
    _ ≤ 1 * ‖v‖ := mul_le_mul_of_nonneg_right h (norm_nonneg _)
    _ = _ := one_mul _
  nlinarith only [lo, a]

variable (active : I → Y → Prop) (d : I → Y → E)

def errors (H v : E) (i : I) : Set Y :=
  {y | active i y ∧ predict v (d i y) ≠ predict H (d i y)}

/-- Depends on the error set extensionally, so both parties select the same error. -/
def applyRow (v : E) (i : I) (B : Set Y) : E :=
  if h : B.Nonempty then v + change v (d i h.some) else v

def update (H v : E) (i : I) : E :=
  applyRow d v i (errors active d H v i)

def correct (S : Set I) (H v : E) : Prop :=
  ∀ i ∈ S, ∀ y, active i y → predict v (d i y) = predict H (d i y)

variable {S : Set I} {H : E}

def margins (S : Set I) (H : E) : Prop :=
  ∀ i ∈ S, ∀ y, active i y → ‖d i y‖ = 1 ∧ 13/80 ≤ |⟪H, d i y⟫|

theorem sameUpdate (m : margins active d S H) (v g : E) (i : I) (hi : i ∈ S)
    (hg : ‖H - g‖ ≤ 1/200) :
    update active d H v i = update active d g v i := by
  have eq : errors active d H v i = errors active d g v i := by
    ext y
    simp only [errors, Set.mem_setOf_eq]
    by_cases h : active i y
    · obtain ⟨ha, hm⟩ := m i hi y h
      rw [stable _ _ _ ha hm hg]
    · simp [h]
  unfold update
  rw [eq]

lemma construct (m : margins active d S H) (hh : ‖H‖ ≤ 1) (fuel : ℕ) (v : E)
    (a : ‖v‖^2 ≤ 37 - (fuel : ℝ)) (b : (37 - (fuel : ℝ)) * (13/80) ≤ ⟪H, v⟫) :
    ∃ l : List I, l.length ≤ fuel ∧ correct active d S H (l.foldl (update active d H) v) ∧
      ∀ g : E, ‖H - g‖ ≤ 1/200 →
        l.foldl (update active d g) v = l.foldl (update active d H) v := by
  induction fuel using Nat.strong_induction_on generalizing v with
  | h k ih =>
    by_cases done : correct active d S H v
    · exact ⟨[], Nat.zero_le _, done, fun _ _ => rfl⟩
    unfold correct at done
    push_neg at done
    obtain ⟨i, hi, y, hy, bad⟩ := done
    have err : (errors active d H v i).Nonempty := ⟨y, hy, bad⟩
    obtain ⟨ha, hm⟩ := m i hi err.some err.some_mem.1
    have bound :
        ‖update active d H v i‖^2 ≤ ‖v‖^2 + 1 ∧
        ⟪H, v⟫ + 13/80 ≤ ⟪H, update active d H v i⟫ := by
      unfold update applyRow
      rw [dif_pos err]
      exact progress _ _ _ ha hm err.some_mem.2
    rcases k with _ | k
    · exfalso
      apply impossible H (update active d H v i) hh
      · norm_num at a
        linarith only [a, bound.1]
      · norm_num at b
        linarith only [b, bound.2]
    · rw [Nat.cast_succ] at a b
      obtain ⟨l, len, good, replay⟩ := ih k (Nat.lt_succ_self k) (update active d H v i)
        (by linarith only [a, bound.1]) (by linarith only [b, bound.2])
      refine ⟨i :: l, Nat.succ_le_succ len, good, ?_⟩
      intro g hg
      simp only [List.foldl_cons, ← sameUpdate active d m v g i hi hg]
      exact replay g hg

/-- One list works for the whole ball of possible observer estimates. -/
theorem synchronize (m : margins active d S H) (hh : ‖H‖ ≤ 1) :
    ∃ l : List I, l.length ≤ 37 ∧ correct active d S H (l.foldl (update active d H) 0) ∧
      ∀ g : E, ‖H - g‖ ≤ 1/200 →
        l.foldl (update active d g) 0 = l.foldl (update active d H) 0 :=
  construct active d m hh 37 0 (by norm_num) (by norm_num)

#print axioms stable
#print axioms progress
#print axioms sameUpdate
#print axioms synchronize
end Anchor
