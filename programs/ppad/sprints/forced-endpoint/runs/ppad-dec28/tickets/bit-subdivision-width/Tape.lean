import Mathlib.Logic.Equiv.Defs

namespace Port
variable {I A W : Type} [DecidableEq I]

def put (r : I ≃ I) (p : I) (z : I → A) (a : A) : I → A :=
  fun j => if r.symm j = p then a else z (r.symm j)

theorem writes (r : I ≃ I) (p : I) (z : I → A) (a : A) :
    put r p z a (r p) = a := by simp [put]

theorem undo (r : I ≃ I) (p : I) (z : I → A) (a : A) :
    put r.symm (r p) (put r p z a) (z p) = z := by
  funext j
  by_cases h : j = p <;> simp [put, h]

theorem fresh (r : I ≃ I) (p : I) (moved : r p ≠ p) (z : I → A) (a : A) :
    put r p z a p = z (r.symm p) ∧ put r p z a (r (r p)) = z (r p) := by
  have h : r.symm p ≠ p := by
    intro e
    have v := congrArg r e
    exact moved (by simpa using v.symm)
  simp [put, h, moved]

-- Lifting a reversible operation at one port preserves the inverse
-- on the whole tape, including every value in the unobserved positions.
def liftPort (r : I ≃ I) (p : I) (op : W → A → Option (W × A)) (w : W) (z : I → A) :
    Option (W × (I → A)) :=
  (op w (z p)).map (fun s => (s.1, put r p z s.2))

theorem liftInverse (r : I ≃ I) (p : I) (f g : W → A → Option (W × A))
    (rev : ∀ w a v b, f w a = some (v,b) → g v b = some (w,a))
    (w v : W) (z t : I → A)
    (step : liftPort r p f w z = some (v,t)) :
    liftPort r.symm (r p) g v t = some (w,z) := by
  cases h : f w (z p) with
  | none => simp [liftPort, h] at step
  | some y =>
    obtain ⟨u,b⟩ := y
    simp [liftPort, h] at step
    obtain ⟨e,d⟩ := step
    subst v t
    simp [liftPort, writes, rev w (z p) u b h, undo]

theorem masked (x y s t : Bool) :
    (x && s) = y ∧ (y && t) = x ↔
    x = y ∧ (x = true → s = true ∧ t = true) := by
  cases x <;> cases y <;> cases s <;> cases t <;> decide

theorem indicators (a b x : Bool) :
    ((a && b) && !x) = false ∧ ((a && !b) && x) = false ↔
    (a = true → b = x) := by
  cases a <;> cases b <;> cases x <;> decide

#print axioms writes
#print axioms undo
#print axioms fresh
#print axioms liftInverse
#print axioms masked
#print axioms indicators
end Port
