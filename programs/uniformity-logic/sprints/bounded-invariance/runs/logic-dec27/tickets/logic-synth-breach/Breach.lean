import Std

/- Arithmetic and quantifiers for the terminal motions. The machine invariant
   giving the bounds on a breach is a separate hand proof. -/
namespace TerminalMotion

def mass (k : Nat) : Nat → Nat
  | 0 => 0
  | x + 1 => mass k x + (k+2)*(x+1)^(k+1)

private theorem lowStep (k y : Nat) :
    (y+1)^(k+1) ≤ y^(k+1) + (k+1)*(y+1)^k := by
  induction k with
  | zero => simp
  | succ k ih =>
    calc
      (y+1)^(k+1+1) = (y+1)^(k+1)*y + (y+1)^(k+1) := by
        rw [Nat.pow_succ _ (k+1), Nat.mul_succ]
      _ ≤ (y^(k+1)+(k+1)*(y+1)^k)*y + (y+1)^(k+1) :=
        Nat.add_le_add_right (Nat.mul_le_mul_right _ ih) _
      _ ≤ (y^(k+1)+(k+1)*(y+1)^k)*(y+1) + (y+1)^(k+1) -
          y^(k+1) := by
        rw [Nat.mul_succ]
        omega
      _ = y^(k+1+1) + (k+1+1)*(y+1)^(k+1) := by
        rw [Nat.add_mul, Nat.mul_assoc (k+1), ← Nat.pow_succ,
            Nat.mul_succ, Nat.pow_succ y (k+1), Nat.succ_mul (k+1)]
        simp only [Nat.succ_eq_add_one]
        omega

private theorem highStep (k y : Nat) :
    y^(k+2) + (k+2)*y^(k+1) + 1 ≤ (y+1)^(k+2) := by
  induction k with
  | zero =>
    simp only [Nat.zero_add, Nat.pow_two, Nat.pow_one]
    rw [Nat.add_mul, Nat.mul_add]
    simp
    omega
  | succ k ih =>
    have h := Nat.mul_le_mul_right (y+1) ih
    rw [← Nat.pow_succ, Nat.mul_succ, Nat.add_mul, Nat.add_mul,
        Nat.mul_assoc (k+2), ← Nat.pow_succ, ← Nat.pow_succ] at h
    change y^(k+2+1) + (k+2+1)*y^(k+2) + 1 ≤ (y+1)^(k+2+1)
    rw [Nat.succ_mul (k+2)]
    simp only [Nat.succ_eq_add_one] at h
    rw [show k+1+1 = k+2 from rfl] at h
    omega

theorem massBounds (k x : Nat) :
    x^(k+2) ≤ mass k x ∧ mass k x + (x+1) ≤ (x+1)^(k+2) := by
  induction x with
  | zero => simp [mass]
  | succ x ih =>
    have a : (x+1)^(k+2) ≤ x^(k+2) + (k+2)*(x+1)^(k+1) := lowStep (k+1) x
    have b := highStep k (x+1)
    rw [mass]
    omega

/-- k+2 is the root degree, B is the first row width, A the scale.
    The upper estimate includes all the extra leader moves and still
    leaves the exact test strictly below the next power. -/
theorem rootRoom {k x A B c : Nat} (hx : 1 ≤ x) (hb : B ≤ A)
    (ha : 2*c*A+3 ≤ A^(k+2)) :
    (A*x)^(k+2) ≤ B^(k+2) + A^(k+2)*mass k x ∧
    B^(k+2) + A^(k+2)*mass k x + (c*(A*(x+1))+1) < (A*(x+1))^(k+2) := by
  have hl := Nat.mul_le_mul_left (A^(k+2)) (massBounds k x).1
  have hu := Nat.mul_le_mul_left (A^(k+2)) (massBounds k x).2
  have hw := Nat.pow_le_pow_left hb (k+2)
  have he := Nat.mul_le_mul_right x ha
  have hm := Nat.le_mul_of_pos_right (c*A) hx
  rw [Nat.mul_add, Nat.mul_succ (A^(k+2))] at hu
  rw [Nat.add_mul, Nat.mul_assoc 2, Nat.mul_assoc 2] at he
  rw [Nat.mul_pow, Nat.mul_pow A (x+1), ← Nat.mul_assoc c, Nat.mul_succ (c*A)]
  omega

section
variable {valid occurs : Nat → Prop} {cut : Nat → Nat}
  (ordered : ∀ i j, i < j → cut i < cut j)
  (complete : ∀ t, valid t → occurs (cut t))
  (localize : ∀ m, occurs m →
    ∃ t, valid t ∧ m ≤ cut t ∧ ∀ s, s < t → cut s < m)
include ordered complete localize

theorem atCut (n : Nat) : occurs (cut n) ↔ valid n := by
  constructor
  · intro h
    obtain ⟨t, ht, last, early⟩ := localize _ h
    have : t = n := by
      rcases Nat.lt_trichotomy t n with a | a | a
      · have := ordered _ _ a
        omega
      · exact a
      · have := early _ a
        omega
    exact this ▸ ht
  · exact complete _

theorem throughCut (n : Nat) :
    (∃ m, m ≤ cut n ∧ occurs m) ↔ ∃ t, t ≤ n ∧ valid t := by
  constructor
  · rintro ⟨m, hm, h⟩
    obtain ⟨t, ht, _, early⟩ := localize _ h
    exact ⟨t, Nat.le_of_not_gt fun a => (Nat.not_lt_of_le hm) (early n a), ht⟩
  · rintro ⟨t, h, ht⟩
    refine ⟨cut t, ?_, complete t ht⟩
    rcases Nat.eq_or_lt_of_le h with rfl | a
    · exact Nat.le_refl _
    · exact Nat.le_of_lt (ordered _ _ a)
end

/-- An integer coefficient times a power of two remains in the same
    dyadic interval after adding less than one such power. -/
theorem sameBand {lo z hi scale extra : Nat} (below : lo ≤ z)
    (above : z < hi) (short : extra < scale) :
    lo*scale ≤ z*scale + extra ∧ z*scale + extra < hi*scale := by
  have hl := Nat.mul_le_mul_right scale below
  have hu := Nat.mul_le_mul_right scale (Nat.succ_le_of_lt above)
  rw [Nat.succ_mul] at hu
  omega

section
variable {ok event : Nat → Prop}
  {band pre target peak cap : Nat → Nat}
  (ordered : ∀ i j, i < j → target i < pre j)
  (fits : ∀ i, pre i ≤ target i)
  (release : ∀ i m, ok i → target i ≤ m → cap m < peak i → event m)
  (origin : ∀ m, event m → ∃ i, ok i ∧ pre i ≤ m ∧ cap m < peak i)
include ordered fits release origin

/-- The cap at a target distinguishes earlier bands, and the
    verifier positions distinguish later inputs in the same band. -/
theorem inBand
    (isolate : ∀ i j, i ≤ j → (cap (target j) < peak i ↔ band i = band j))
    (n : Nat) :
    event (target n) ↔ ∃ i, ok i ∧ i ≤ n ∧ band i = band n := by
  constructor
  · intro h
    obtain ⟨i, a, b, c⟩ := origin _ h
    have hle : i ≤ n := Nat.le_of_not_gt fun hi => Nat.not_lt_of_le b (ordered n i hi)
    exact ⟨i, a, hle, (isolate _ _ hle).mp c⟩
  · rintro ⟨i, a, b, c⟩
    have hle : target i ≤ target n := by
      rcases Nat.eq_or_lt_of_le b with rfl | h
      · exact Nat.le_refl _
      · exact Nat.le_trans (Nat.le_of_lt (ordered i n h)) (fits n)
    exact release i _ a hle ((isolate i n b).mpr c)

theorem allBands (cross : ∀ i, cap (target i) < peak i) (n : Nat) :
    (∃ m, m ≤ target n ∧ event m) ↔ ∃ i, ok i ∧ i ≤ n := by
  constructor
  · rintro ⟨m, b, e⟩
    obtain ⟨i, h, p, _⟩ := origin _ e
    exact ⟨i, h, Nat.le_of_not_gt fun hi =>
      Nat.not_lt_of_le (Nat.le_trans p b) (ordered n i hi)⟩
  · rintro ⟨i, h, b⟩
    refine ⟨target i, ?_, release i _ h (Nat.le_refl _) (cross i)⟩
    rcases Nat.eq_or_lt_of_le b with rfl | a
    · exact Nat.le_refl _
    · exact Nat.le_trans (Nat.le_of_lt (ordered i n a)) (fits n)
end

#print axioms sameBand
#print axioms inBand
#print axioms allBands
#print axioms rootRoom
#print axioms atCut
#print axioms throughCut
end TerminalMotion
