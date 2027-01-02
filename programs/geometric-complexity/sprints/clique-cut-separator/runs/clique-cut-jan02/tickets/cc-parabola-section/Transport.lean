import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith

namespace LiteralTransport

noncomputable def move (r x y : ℝ) : ℝ := x - min x r + min y r

theorem range_and_sum {r x y M : ℝ} (hr : 0 ≤ r)
    (hX : x ≤ M) (hy : 0 ≤ y) (hY : y ≤ M) :
    (0 ≤ move r x y ∧ move r x y ≤ M) ∧ move r x y + move r y x = x+y := by
  unfold move
  refine ⟨⟨?_, ?_⟩, by linarith⟩
  · exact add_nonneg (sub_nonneg.mpr (min_le_left _ _)) (le_min hy hr)
  · rcases le_total x r with h | h
    · rw [min_eq_left h]
      linarith [min_le_left y r]
    · rw [min_eq_right h]
      linarith [min_le_right y r]

/-- One comparison, read in reverse.
The two outgoing signals obey the desired value throughout a band.
It propagates to each incoming key in the band shrunk by δ. -/
theorem reverse_band {a b c R δ r M x y v : ℝ}
    (hδ : 0 ≤ δ)
    (straight : a ≤ b → r = 0)
    (swap : b + δ ≤ a → M ≤ r)
    (hx : 0 ≤ x) (hX : x ≤ M) (hy : 0 ≤ y) (hY : y ≤ M)
    (lo : c-R ≤ min a b → min a b ≤ c+R → x = v)
    (hi : c-R ≤ max a b → max a b ≤ c+R → y = v) :
    (c-(R-δ) ≤ a → a ≤ c+(R-δ) → move r x y = v) ∧
    (c-(R-δ) ≤ b → b ≤ c+(R-δ) → move r y x = v) := by
  unfold move
  rcases le_total a b with h | h
  · rw [min_eq_left h] at lo
    rw [max_eq_right h] at hi
    rw [straight h, min_eq_right hx, min_eq_right hy]
    constructor
    · intro l u
      linarith [lo (by linarith) (by linarith)]
    · intro l u
      linarith [hi (by linarith) (by linarith)]
  · rw [min_eq_right h] at lo
    rw [max_eq_left h] at hi
    rcases le_total (b+δ) a with g | g
    · rw [min_eq_left (hX.trans (swap g)), min_eq_left (hY.trans (swap g))]
      constructor
      · intro l u
        linarith [hi (by linarith) (by linarith)]
      · intro l u
        linarith [lo (by linarith) (by linarith)]
    · constructor <;> intro l u <;>
        rw [lo (by linarith) (by linarith), hi (by linarith) (by linarith)] <;>
        linarith

/-- Only strictly intermediate capacities can carry the second part. -/
theorem split {t d v : ℝ} (ht : d ≤ t) (hv : 0 ≤ v) (hb : v ≤ d) :
    let h := min v (max 0 (2*d - t))
    0 ≤ h ∧ h ≤ v ∧ (0 < h → min t (2*d) = t) ∧
    0 ≤ v-h ∧ v-h ≤ min d (t-d) := by
  dsimp
  have hz := le_min hv (le_max_left (0:ℝ) (2*d-t))
  have hw := min_le_left v (max 0 (2*d-t))
  refine ⟨hz, hw, ?_, sub_nonneg.mpr hw, le_min (by linarith) ?_⟩
  · intro e
    apply min_eq_left
    by_contra! hn
    rw [max_eq_left (by linarith : 2*d-t ≤ 0)] at e
    linarith [min_le_right v (0:ℝ)]
  · rcases le_total v (max 0 (2*d-t)) with h | h
    · rw [min_eq_left h]
      linarith
    · rw [min_eq_right h]
      linarith [le_max_right (0:ℝ) (2*d-t)]

#print axioms range_and_sum
#print axioms reverse_band
#print axioms split
end LiteralTransport
