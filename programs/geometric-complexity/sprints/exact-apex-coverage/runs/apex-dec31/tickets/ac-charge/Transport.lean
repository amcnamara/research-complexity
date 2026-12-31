import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

/- The two continuous arrays have a common scale cap. A single side
   makes only full moves or exact identities for the whole sequence. -/
namespace ChargeTransport

structure Stage where
  b : ℝ
  u : ℝ
  hb : 0 ≤ b
  hu : 0 ≤ u

def slow (s : Stage) : ℝ := max 0 (s.u - 2 * s.b)
def carry (s : Stage) : ℝ := 2 * max 0 (s.u - 4 * s.b)
def clean (width : Stage → ℝ) (s : Stage) :=
  width s = 0 ∨ 2 * s.b ≤ width s

def valid : ℝ → List Stage → Prop
  | _, [] => True
  | d, s :: ss => s.u ≤ d ∧ valid (carry s) ss

theorem stopped (ss : List Stage) (h : valid 0 ss) :
    ∀ s ∈ ss, s.u = 0 ∧ slow s = 0 := by
  induction ss with
  | nil => simp
  | cons a ss ih =>
    obtain ⟨ha, ht⟩ := h
    have hb := a.hb
    have hz := le_antisymm ha a.hu
    have hc : carry a = 0 := by
      rw [carry, max_eq_left (by linarith : a.u - 4*a.b ≤ 0)]
      ring
    rw [hc] at ht
    intro s hs
    rcases List.mem_cons.mp hs with rfl | hs
    · exact ⟨hz, max_eq_left (by linarith)⟩
    · exact ih ht s hs

theorem shared_side (ss : List Stage) (d : ℝ) (h : valid d ss) :
    (∀ s ∈ ss, clean Stage.u s) ∨ (∀ s ∈ ss, clean slow s) := by
  induction ss generalizing d with
  | nil => simp
  | cons a ss ih =>
    have ht : valid (carry a) ss := h.2
    by_cases hc : a.u ≤ 4 * a.b
    · have he : carry a = 0 := by
        rw [carry, max_eq_left (by linarith : a.u - 4*a.b ≤ 0)]
        ring
      rw [he] at ht
      by_cases hu : 2 * a.b ≤ a.u
      · left
        intro s hs
        rcases List.mem_cons.mp hs with rfl | hs
        · exact Or.inr hu
        · exact Or.inl (stopped ss ht s hs).1
      · right
        intro s hs
        rcases List.mem_cons.mp hs with rfl | hs
        · exact Or.inl (max_eq_left (by linarith))
        · exact Or.inl (stopped ss ht s hs).2
    · have hb := a.hb
      rcases ih _ ht with h₁ | h₂
      · left
        exact List.forall_mem_cons.mpr ⟨Or.inr (by linarith), h₁⟩
      · right
        exact List.forall_mem_cons.mpr
          ⟨Or.inr (le_trans (by linarith : 2*a.b ≤ a.u-2*a.b) (le_max_right _ _)), h₂⟩

theorem ordered (s : Stage) (h : 8*s.b ≤ s.u) :
    2*s.b ≤ s.u ∧ 2*s.b ≤ slow s ∧ 8*s.b ≤ carry s := by
  have hb := s.hb
  unfold slow carry
  have h₁ := le_max_right (0:ℝ) (s.u - 2*s.b)
  have h₂ := le_max_right (0:ℝ) (s.u - 4*s.b)
  constructor
  · linarith
  constructor <;> linarith

def move (w a b : ℝ) := a + max (-w) (min w (b-a))

theorem fixed (a b : ℝ) : move 0 a b = a := by
  simp [move, max_eq_left (min_le_left (0:ℝ) (b-a))]

theorem full (w a b : ℝ) (h : |b-a| ≤ w) : move w a b = b := by
  obtain ⟨l,u⟩ := abs_le.mp h
  rw [move, min_eq_right u, max_eq_right l]
  ring

theorem reverse_move (w n b a c : ℝ) (hn : 0 ≤ n) (hw : 2*b ≤ w)
    (ha : 0 ≤ a ∧ a ≤ n*b) (hc : 0 ≤ c ∧ c ≤ n*b) :
    move (n*w) a c = c := by
  have := mul_le_mul_of_nonneg_left hw hn
  apply full
  rw [abs_le]
  constructor <;> linarith [ha.1,ha.2,hc.1,hc.2]

theorem ranked_pair (x y r s v w : ℝ) (ha : |v| ≤ r) (hb : |w| ≤ s)
    (hr : 4*r ≤ y-x) (hs : 4*s ≤ y-x) :
    move (max 0 (y-x)) v w = w ∧ move (max 0 (y-x)) w v = v := by
  obtain ⟨al,au⟩ := abs_le.mp ha
  obtain ⟨bl,bu⟩ := abs_le.mp hb
  have := le_max_right 0 (y-x)
  constructor <;> apply full <;> rw [abs_le] <;> constructor <;> linarith

theorem lifting (a b c d : ℝ) :
    max (a+d) (c+b) - (b+d) = max (a-b) (c-d) ∧
    (a+d) - (c+b) = (a-b) - (c-d) := by
  rw [← max_sub_sub_right]
  constructor
  · congr 1 <;> ring
  · ring

#print axioms stopped
#print axioms shared_side
#print axioms ordered
#print axioms fixed
#print axioms full
#print axioms reverse_move
#print axioms ranked_pair
#print axioms lifting

end ChargeTransport
