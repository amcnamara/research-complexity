import Lower

namespace Six

open RoundedTest RawWinding

set_option maxHeartbeats 1300000

/-- One common population 2q+r+1, one supplied right negative. -/
def moment (q r : ℕ) (g : Rule) : F :=
  (g 0 (r+2*q) (2*q-1) + g 0 (r+2*q) (3*q-1)) +
  (g q (r+q) (3*q-1) + g q (r+q) (5*q-1)) +
  (g (2*q) r (5*q-1) + g (2*q) r (6*q-1))

theorem column (p r i j l : ℕ) (low : i+j+l < 3*2^p) :
    moment (2^p) r (col i j l) = 0 := by
  let q := 2^p
  have h : 0 < q := Nat.two_pow_pos _
  change i+j+l < 3*q at low
  change moment q r _ = _
  unfold moment col
  by_cases small : l < q
  · have e (x : ℕ) : C (x+q) l = C x l := unchanged p _ _ small
    have a := e (2*q-1)
    have b := twice_step p (3*q-1) l (by omega)
    have c := e (5*q-1)
    change C (3*q-1+2*q) l = _ at b
    rw [show 2*q-1+q=3*q-1 by omega] at a
    rw [show 3*q-1+2*q=5*q-1 by omega] at b
    rw [show 5*q-1+q=6*q-1 by omega] at c
    rw [c,b,a,twice,twice,zero_add,zero_add,twice]
  · by_cases mid : l < 2*q
    · have e (x k : ℕ) (hk : k < 2*q) : C (x+2*q) k = C x k := by
        rw [show 2*q=2^(p+1) by unfold q; rw [pow_succ, Nat.mul_comm]] at hk ⊢
        exact unchanged _ _ _ hk
      have b := e (3*q-1) l mid
      have a := e 0 i (by omega)
      have c := e (2*q-1+2*q) l mid
      rw [show 3*q-1+2*q=5*q-1 by omega] at b
      rw [Nat.zero_add] at a
      rw [show 2*q-1+2*q+2*q=6*q-1 by omega, e _ _ mid] at c
      rw [b,c,a,e r j (by omega),twice,add_zero,add_comm (_ * C (3*q-1) l) (_ * C (2*q-1) l),twice]
    · have a := unchanged p 0 i (by omega)
      change C (0+q) i = _ at a
      rw [Nat.zero_add] at a
      have b : C (2*q) i = C 0 i := by
        rw [two_mul, show C (q+q) i = C q i from unchanged p q i (by omega), a]
      have c : C (6*q-1) l = C (2*q-1) l := by
        rw [show 6*q-1=2*q-1+2^(p+2) by rw [pow_add]; unfold q; omega]
        apply unchanged
        rw [pow_add]
        unfold q at low
        omega
      rw [b,a,twice_step p r j (by omega),unchanged p r j (by omega),c]
      rw [← RoundedTest.cancel, add_comm (_ * C (5*q-1) l) (_ * C (2*q-1) l), twice]

lemma add (q r : ℕ) (a b : Rule) :
    moment q r (fun x y z => a x y z + b x y z) = moment q r a + moment q r b := by
  simp only [moment]
  ac_rfl

/-- Only impose the margin at the named population. -/
def At (q k : ℕ) (g : Rule) : Prop :=
  ∀ B F W, 1 ≤ F → B+F+1 = k → 4*q ≤ W+F+1 → W ≤ B+4*q →
    (B+F+12*q ≤ 3*W+1 ∨ B+F+3*W+2 ≤ 12*q) →
    g B F W = if 4*q ≤ W then 1 else 0

theorem forced {q r : ℕ} (lo : 1 ≤ r) (hi : r+2 ≤ q)
    (g : Rule) (ok : At q (2*q+r+1) g) : moment q r g = 1 := by
  unfold moment
  repeat' first
    | rw [ok _ _ _ (by omega) (by omega) (by omega) (by omega) (by omega)]
    | rw [if_pos (by omega)]
    | rw [if_neg (by omega)]
  decide

theorem lower (p r : ℕ) (lo : 1 ≤ r) (hi : r+2 ≤ 2^p) (L : List Term)
    (low : ∀ z ∈ L, z.1+z.2.1+z.2.2 < 3*2^p) :
    ¬At (2^p) (2*2^p+r+1) (value 1 L) := by
  have zero : moment (2^p) r (value 1 L) = 0 := by
    induction L with
    | nil => simp [moment,value]
    | cons t L ih =>
      obtain ⟨i,j,l⟩ := t
      rw [value, mul_one, add, column p r i j l (low _ (List.mem_cons_self ..)),
        ih (fun z hz => low z (List.mem_cons_of_mem _ hz)), zero_add]
  intro ok
  have h := forced lo hi _ ok
  rw [zero] at h
  exact zero_ne_one h

#print axioms column
#print axioms forced
#print axioms lower
end Six
