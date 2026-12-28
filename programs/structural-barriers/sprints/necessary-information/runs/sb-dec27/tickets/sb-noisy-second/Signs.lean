import Scores

/-! False denotes the positive sign. Boolean inequality is sign multiplication.
    Compare at a common question, then read on a fresh independent tape. -/
noncomputable section
namespace PairScores

variable {Ω : Type*} [Fintype Ω] (p : Law Ω)

def signed (answer : Bool) (c : Ω → Bool) := fun r => answer != c r

def err (dec : Ω → Bool → Bool) (code : Ω → Bool) (goal : Bool) :=
  avg p fun r => hit (dec r (code r)) goal

lemma orientationBit (dec : Bool → Bool) (msg plusMsg minusMsg goal : Bool) :
    hit (goal != dec false) msg ≤
    hit (dec msg) goal + hit (dec plusMsg) false + hit (dec minusMsg) true := by
  cases msg <;> cases plusMsg <;> cases minusMsg <;> cases goal <;>
    cases hf : dec false <;> cases ht : dec true <;> norm_num [hit]

/-- The two witnesses need only share the decoder and question. -/
theorem orient (dec : Ω → Bool → Bool) (msg plusMsg minusMsg : Ω → Bool)
    (goal : Bool) (e : err p dec msg goal ≤ 1/100)
    (ep : err p dec plusMsg false ≤ 1/100)
    (em : err p dec minusMsg true ≤ 1/100) :
    dist p (signed goal (fun r => dec r false)) msg ≤ 3/100 := by
  have bad := mono p fun r => orientationBit (dec r) (msg r) (plusMsg r) (minusMsg r) goal
  rw [plus, plus] at bad
  unfold err at e ep em
  unfold dist signed
  linarith

lemma triangleBit (a b c : Bool) : hit a c ≤ hit a b + hit b c := by
  cases a <;> cases b <;> cases c <;> norm_num [hit]

lemma triangle (a b c : Ω → Bool) : dist p a c ≤ dist p a b + dist p b c := by
  unfold dist
  rw [← plus]
  exact mono p fun r => triangleBit (a r) (b r) (c r)

lemma symmDist (a b : Ω → Bool) : dist p a b = dist p b a := by
  have eq : ∀ r, hit (a r) (b r) = hit (b r) (a r) := by
    intro r
    simp only [hit, eq_comm]
  simp only [dist, eq]

theorem shared (a b m : Ω → Bool) (ha : dist p a m ≤ 3/100)
    (hb : dist p b m ≤ 3/100) : dist p a b ≤ 6/100 := by
  have h := triangle p a m b
  rw [symmDist p m b] at h
  linarith

def readError (w c : Ω → Bool) (goal : Bool) :=
  avg p fun r => hit (w r != c r) goal

lemma readDistance (w c : Ω → Bool) (goal : Bool) :
    readError p w c goal = dist p w (signed goal c) := by
  unfold readError dist signed
  congr 1
  funext r
  cases goal <;> cases hw : w r <;> cases hc : c r <;> rfl

/-- A hit compared with a true tile at a common question, even one different
    from the eventual question. Both comparisons must use the same vote. -/
theorem hitError (w k c vote : Ω → Bool) (goal : Bool)
    (ok : dist p k (signed goal c) ≤ 6/100)
    (wk : dist p w vote ≤ 6/100) (kk : dist p k vote ≤ 6/100) :
    readError p w c goal ≤ 18/100 := by
  rw [readDistance]
  have h := triangle p w vote k
  rw [symmDist p vote k] at h
  linarith [triangle p w k (signed goal c)]

theorem defaultError (w k c : Ω → Bool) (goal : Bool)
    (ok : dist p k (signed goal c) ≤ 6/100)
    (wk : dist p w k < 1/4) :
    readError p w c goal ≤ 31/100 := by
  rw [readDistance]
  linarith [triangle p w k (signed goal c)]

#print axioms orient
#print axioms shared
#print axioms hitError
#print axioms defaultError

end PairScores
