import Std

/-! Local reciprocal-pair lemmas. No hypotheses on the running time of a separator. -/
namespace JointOccurrence

def fGuard (b : Bool) (p : Bool × Bool) := (b, p.1)
def gGuard (q : Bool × Bool) := (q.1 && !q.2, false)

theorem directed :
    ∀ (b : Bool) (p q : Bool × Bool),
      (q = fGuard b p ∧ p = gGuard q) ↔
      (b = false ∧ p = (false, false) ∧ q = (false, false)) := by
  rintro b ⟨u, v⟩ ⟨w, z⟩
  cases b <;> cases u <;> cases v <;> cases w <;> cases z <;> decide

/-- Even deleting possible ones on the backward shift cannot sustain
    nonconstant activity on a reciprocal pair. -/
theorem cyclic (R : Nat) (a : Nat → Bool) (wrap : a R = a 0)
    (step : ∀ j, j < R → a j = true → a (j+1) = true) :
    ∀ j, j ≤ R → a j = a 0 := by
  have propagate : ∀ i j, i ≤ j → j ≤ R → a i = true → a j = true := by
    intro i j hij
    induction hij with
    | refl => exact fun _ h => h
    | @step j _ ih =>
        intro h hj
        exact step j (by omega) (ih (by omega) hj)
  intro j hj
  have toZero : a j = true → a 0 = true := by
    intro h
    rw [← wrap]
    exact propagate j R hj (by omega) h
  have fromZero := propagate 0 j (by omega) hj
  cases ha : a j <;> cases hb : a 0 <;> simp_all

/-- End slot activity: each backward row may suppress a one,
    and all incoming flags must hold when any copy survives. -/
theorem lastSlot (R : Nat) (a i : Nat → Bool) (wrap : a R = a 0)
    (eqn : ∀ j, j < R → a j = (a (j+1) && i j)) :
    (∀ j, j ≤ R → a j = a 0) ∧
    (a 0 = true → ∀ j, j < R → i j = true) := by
  have same := cyclic R a wrap (by
    intro j hj on
    rw [eqn j hj, Bool.and_eq_true] at on
    exact on.1)
  refine ⟨same, ?_⟩
  intro on j hj
  have h : a j = true := (same j (by omega)).trans on
  rw [eqn j hj, Bool.and_eq_true] at h
  exact h.2

/-- One direction refreshes n wires from an old prefix of length k.
    All new wires may be in the same level. The reverse direction
    copies the k common wires. Root rules are fixed by their seed.
    The dependency hypothesis holds for a gate whose parents are
    earlier wires in the old prefix. -/
theorem level_exact (k n : Nat) (hk : k ≤ n)
    (rule : Nat → (Nat → Bool) → Bool) (src dst truth : Nat → Bool)
    (deps : ∀ t, t < n → ∀ u v, (∀ j, j < t → j < k → u j = v j) →
      rule t u = rule t v)
    (refresh : ∀ t, t < n → dst t = rule t src)
    (copy : ∀ j, j < k → src j = dst j)
    (trace : ∀ t, t < n → truth t = rule t truth) :
    (∀ t, t < n → dst t = truth t) ∧ (∀ j, j < k → src j = truth j) := by
  have exactDst : ∀ t, t < n → dst t = truth t := by
    intro t
    induction t using Nat.strongRecOn with
    | ind t ih =>
      intro ht
      rw [refresh t ht, trace t ht]
      apply deps t ht
      intro j hj hjk
      exact (copy j hjk).trans (ih j hj (by omega))
  exact ⟨exactDst, fun j hj => (copy j hj).trans (exactDst j (by omega))⟩

#print axioms directed
#print axioms cyclic
#print axioms lastSlot
#print axioms level_exact

end JointOccurrence
