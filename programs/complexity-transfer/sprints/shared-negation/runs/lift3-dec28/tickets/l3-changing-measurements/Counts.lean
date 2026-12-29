import Mathlib.Tactic

namespace ExteriorCounts

/-- The clipped unary outside count for a parent of length m. -/
def clip (m a outside : ℕ) := min (m+1) (m+1+outside-a)

theorem descend {l r w a outside sibling : ℕ} (idx : w ≤ l) (bound : sibling ≤ r) :
    l+r+1-w ≤ clip (l+r) a outside + sibling ↔
      a ≤ outside+sibling+w := by
  unfold clip
  omega

def live (a p rest w : ℕ) := w ≤ p ∧ a ≤ rest+w

theorem child {a p q rest u v : ℕ} (hu : u ≤ p) (hv : v ≤ q)
    (h : live a (p+q) rest (u+v)) :
    live a p (rest+q) u ∧ live a q (rest+p) v := by
  unfold live at *
  omega

theorem split {a p q rest w : ℕ} (h : live a (p+q) rest w) :
    ∃ u v, u + v = w ∧ live a p (rest+q) u ∧ live a q (rest+p) v := by
  unfold live at *
  exact ⟨min p w, w - min p w, by omega, by omega⟩

theorem arc {a p q rest w u v g : ℕ}
    (top : p+q+rest < a+g)
    (hw : live a (p+q) rest w)
    (hu : live a p (rest+q) u)
    (hv : live a q (rest+p) v)
    (congr : w % (2*g+1) = (u+v) % (2*g+1)) :
    w = u+v := by
  unfold live at *
  let m := 2*g+1
  have x := Nat.mod_add_div w m
  have y := Nat.mod_add_div (u+v) m
  change w % m = (u+v) % m at congr
  rcases lt_trichotomy (w / m) ((u+v) / m) with h|h|h
  · have hh := Nat.mul_le_mul_left m h
    rw [Nat.mul_succ] at hh
    omega
  · rw [h, congr] at x
    omega
  · have hh := Nat.mul_le_mul_left m h
    rw [Nat.mul_succ] at hh
    omega

#print axioms descend
#print axioms child
#print axioms split
#print axioms arc
end ExteriorCounts
