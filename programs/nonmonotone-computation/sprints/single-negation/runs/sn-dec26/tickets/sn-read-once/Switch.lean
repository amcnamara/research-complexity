import Std

/-! Boolean identities in cuts.md. H is evaluated at a fixed seed word.
The two parts q and r' of the conflict may both be on. -/

namespace ReadOnce

def base (H : Bool → Bool) (g u v q r c z : Bool) :=
  (u && H z) || ((v && (q || r)) &&
    (z || (r && g) || ((v && q) && (r || u || c))))

def retained (H : Bool → Bool) (g u v q r' r c z : Bool) :=
  base H g u v q r c z || ((v && r') && (r || u || c))

theorem answer (H : Bool → Bool) (g u v q r c : Bool) :
    base H g u v q r c (!(g || (v && q))) =
      ((u && H (!g)) || (v && r) || ((v && q) && (u || c))) := by
  cases v <;> cases q <;> cases r <;> cases g <;> cases u <;> simp [base]

theorem exact (H : Bool → Bool) (g u v q r' r c : Bool) :
    retained H g u v q r' r c (!(g || (v && q))) =
    base H g u v (q || r') r c (!(g || (v && (q || r')))) := by
  unfold retained
  rw [answer, answer]
  cases v <;> cases q <;> cases r' <;> cases u <;> cases r <;> simp

theorem low (H : Bool → Bool) (g u v q r' r c : Bool) :
    retained H g u v q r' r c false =
    base H g u v (q || r') r c false := by
  cases v <;> cases q <;> cases r' <;> cases u <;> cases r <;> simp [retained, base]

theorem high (H : Bool → Bool) (g u v q r' r c : Bool) :
    retained H g u v q r' r c true =
      ((u && H true) || (v && (q || r)) || ((v && r') && (r || u || c))) := by
  simp [retained, base]

theorem test_edge (H : Bool → Bool) (g q r' : Bool) :
    retained H g false true q r' false false true = q ∧
    retained H g false true q r' false false (!(g || (true && q))) = false := by
  rw [high, exact, answer]
  simp

#print axioms answer
#print axioms exact
#print axioms low
#print axioms high
#print axioms test_edge

end ReadOnce
