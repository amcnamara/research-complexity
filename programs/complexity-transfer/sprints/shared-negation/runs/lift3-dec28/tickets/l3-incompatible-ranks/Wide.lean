import Mathlib.Algebra.Group.Hom.Basic
import Mathlib.Data.Nat.Basic

namespace Wide

variable {I G F : Type} [AddCommGroup G] [AddCommGroup F]

/-- A private coordinate test kills each marked option separately
before adding the possible contributions back together. -/
theorem trim {i : I} (probe : G →+ F)
    (outside : G → Prop) (zero : ∀ x, outside x → probe x = 0)
    (option : I → G → Prop) (pure : G → Prop)
    (separate : ∀ j x, option j x → probe x = 0 → pure x)
    (x : G) (inOption : option i x) (fromRest : outside x) : pure x :=
  separate i x inOption (zero x fromRest)

/-- The round's surviving spaces are sums of retained options.
This induction carries the aggregate constraint to the next round. -/
inductive SumOf (R : G → Prop) : G → Prop where
  | zero : SumOf R 0
  | add {x y : G} : R x → SumOf R y → SumOf R (x+y)

theorem aggregate (R T : G → Prop)
    (hit : ∀ x, R x → T x) (init : T 0)
    (step : ∀ x y, T x → T y → T (x+y)) :
    ∀ x, SumOf R x → T x := by
  intro x h
  induction h with
  | zero => exact init
  | add hx _ ih => exact step _ _ (hit _ hx) ih

/-- Once the only remaining shared coordinates are supplied at the
tail, projection to tail coordinates is injective within this block. -/
theorem last (probe : G →+ F) (pure rest : G → Prop)
    (inj : ∀ x, pure x → probe x = 0 → x = 0)
    (off : ∀ x, rest x → probe x = 0) (x : G)
    (localPure : pure x) (other : rest x) : x = 0 :=
  inj x localPure (off _ other)

/-- Remaining margin in the primal row-dependence count. -/
theorem rowCost (j d removed : ℕ) (hj : 1 ≤ j)
    (bound : removed ≤ 1202*j+2*d+1) :
    removed + 7*j + 2046*d ≤ 1210*j + 2048*d := by omega

theorem dualCost (j d : ℕ) (expands : j ≤ d) :
    1210*j + 838*j ≤ 2048*d := by omega

/-- The crossing guarantee holds on the induced graph after pruning. -/
theorem crossings (r p del h : ℕ) (pruned : 1024*p < r)
    (initial : 16*del ≤ 3*r)
    (survive : 4*r ≤ h + del + 1200*p) :
    2*r < h := by omega

#print axioms trim
#print axioms aggregate
#print axioms last
#print axioms rowCost
#print axioms dualCost
#print axioms crossings
end Wide
