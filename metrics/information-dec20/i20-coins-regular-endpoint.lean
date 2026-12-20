import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

namespace CriticalPosterior

/-- Equal posteriors after a shared observation give one scale on
every connected component of the coarser support. The premise 'edge'
is equality after cancelling the observation likelihood. -/
theorem propagate {ι : Type} (p q : ι → ℝ) (r : ι → ι → Prop)
    (pos : ∀ i, 0 < p i)
    (edge : ∀ i j, r i j → ∀ a : ℝ, q i = a * p i → q j = a * p j)
    {i j : ι} (h : Relation.ReflTransGen r i j) :
    q j = q i / p i * p j := by
  induction h with
  | refl => exact (div_mul_cancel₀ _ (pos i).ne').symm
  | tail _ step ih => exact edge _ _ step _ ih

theorem edgeScale {p q p' q' u v a : ℝ}
    (hu : 0 < u) (hp : 0 < p) (start : q = a*p)
    (post : q*u = p*v) (post' : q'*u = p'*v) :
    q' = a*p' := by
  have key : a*u = v := by
    apply mul_left_cancel₀ hp.ne'
    rw [← post, start]
    ring
  apply mul_right_cancel₀ hu.ne'
  rw [post', ← key]
  ring

/-- Half-subset chain bound, after summing over complementary sets. -/
theorem half {h pieces gap b : ℝ}
    (tc : h = pieces - gap) (chain : h ≤ pieces - b / 2) :
    b ≤ 2 * gap := by linarith

#print axioms propagate
#print axioms edgeScale
#print axioms half
end CriticalPosterior
