import Mathlib.Tactic

namespace TwoChanges

abbrev Word := ℕ → Bool
variable {X : Type} [LinearOrder X]

/-- At an untouched source, two different singleton trials giving
different digits on a common prefix still order the raw points. -/
theorem rawOrder {i : ℕ} {y z : Word} {x x' : X} (B : X → Word → Bool)
    (mono : ∀ a b, a ≤ b → ∀ p q : Word, (∀ h, h < i → p h = q h) →
      B a p ≤ B b q)
    (same : ∀ h, h < i → y h = z h)
    (early : B x y = false) (late : B x' z = true) : x < x' := by
  by_contra! bad
  have no := mono x' x bad z y (fun h lt => (same h lt).symm)
  rw [early, late] at no
  exact (by decide : ¬ (true ≤ false)) no

def clamp (p : Word) (i : ℕ) (c : Bool) : Word :=
  fun h => if h = i then c else !(p h)

def supplied (p : Word) : Word := fun h => !(p h)

/-- The positive target reads output supplies. Its first trial is at
a different target, so the value at this target is ordinary. -/
theorem second {i j : ℕ} {y z : Word} {x x' : X} (B : X → Word → Bool)
    (mono : ∀ a b, a ≤ b → ∀ p q : Word, (∀ h, h < j → p h ≤ q h) →
      B a p ≤ B b q)
    (raw : x < x') (rest : ∀ h, h < j → h ≠ i → z h ≤ y h)
    (witness : B x (supplied y) = true) (miss : B x' (supplied z) = false) :
    B x' (clamp z i true) ≠ B x' (supplied z) := by
  have dom (h : ℕ) (hj : h < j) : supplied y h ≤ clamp z i true h := by
    by_cases hi : h = i
    · simp only [clamp, if_pos hi]; exact Bool.le_true _
    have hz := rest h hj hi
    simp only [supplied, clamp, if_neg hi]
    cases hz' : z h <;> cases hy' : y h <;> rw [hz', hy'] at hz <;>
      first | decide | exact False.elim ((by decide : ¬ (true ≤ false)) hz)
  have cmp := mono x x' raw.le _ _ dom
  intro eq
  rw [witness, eq, miss] at cmp
  exact (by decide : ¬ (true ≤ false)) cmp

/-- In the pooled density calculation the number of late pairs is b. -/
theorem density (b d z : ℝ) (mass : z ≤ 4)
    (var : (4*z-b*d)^2 ≤ 3*b*d) : b*d ≤ 35 := by
  nlinarith [sq_nonneg (4*z-b*d+3)]

/-- Given conserved capital, too many forecasts force a sufficiently
large loss or an exponentially rare event. Integer floor is harmless. -/
theorem manyHits (a hits errors : ℕ) (quota : a ≤ 64*hits)
    (few : 256*errors ≤ a) (cap : ℝ)
    (reserve : (3/2 : ℝ)^((hits:ℤ)-2*(errors:ℤ)) ≤ cap) :
    (3/2 : ℝ)^(a/128) ≤ cap := by
  apply le_trans _ reserve
  rw [← zpow_natCast]
  exact zpow_le_zpow_right₀ (by norm_num) (by omega)

/-- Counts of points with high first-fault multiplicity. -/
theorem discard {W : Type} (S T : Finset W) (a b n : ℕ) (e : W → ℕ)
    (sub : T ⊆ S) (bad : ∀ x ∈ T, a ≤ 256 * e x)
    (budget : b * ∑ x ∈ S, e x ≤ 35 * n) :
    a*b*T.card ≤ 8960*n := by
  have ha : T.card * a ≤ 256 * ∑ x ∈ T, e x := by
    simpa [Finset.mul_sum] using
      (Finset.sum_le_sum (s := T) (f := fun _ => a) (g := fun x => 256 * e x) bad)
  have hsum : ∑ x ∈ T, e x ≤ ∑ x ∈ S, e x :=
    Finset.sum_le_sum_of_subset_of_nonneg sub (fun _ _ _ => Nat.zero_le _)
  calc
    _ = b * (T.card*a) := by ring
    _ ≤ b * (256 * ∑ x ∈ S, e x) :=
        Nat.mul_le_mul_left _ (ha.trans (Nat.mul_le_mul_left 256 hsum))
    _ = 256 * (b * ∑ x ∈ S, e x) := by ring
    _ ≤ 256 * (35*n) := Nat.mul_le_mul_left _ budget
    _ = _ := by ring

/-- Disallow the oriented trigger. Sign zero reverses the word order. -/
def usable (S : Set Word) (s : Bool) (i j : ℕ) (w : Word) : Prop :=
  w i = s ∧ w j = s ∧
  ¬ ∃ y ∈ S, y i = !s ∧ y j = s ∧
    (∀ h, h < i → y h = w h) ∧ (∀ h, h < j → h ≠ i → w h = s → y h = s)

def put (z : Word) (i : ℕ) (s : Bool) : Word := fun h => if h = i then s else z h

/-- Covers label monotonicity for sign one and both end collisions
for equal underlying backgrounds, including sign zero. -/
theorem ordered {S : Set Word} {s : Bool} {i j i' : ℕ} {z z' : Word}
    (ij : i < j) (ii' : i < i')
    (source : z i = !s) (same : ∀ h, h ≤ i → z h = z' h)
    (dom : ∀ h, z h = s → z' h = s)
    (use : usable S s i j (put z i s))
    (other : put z' i' s ∈ S) : False := by
  obtain ⟨_, hit, no⟩ := use
  simp only [put, if_neg ij.ne'] at hit
  apply no
  refine ⟨_, other, ?_, ?_, ?_, ?_⟩
  · simp [put, ii'.ne, ← same i le_rfl, source]
  · by_cases eq : j = i'
    · simp [put, eq]
    · simpa [put, eq] using dom j hit
  · intro h hi
    simp [put, hi.ne, (hi.trans ii').ne, same h hi.le]
  · intro h _ hi val
    by_cases eq : h = i'
    · simp [put, eq]
    · simp only [put, if_neg hi] at val
      simpa [put, eq] using dom h val

#print axioms rawOrder
#print axioms second
#print axioms density
#print axioms manyHits
#print axioms discard
#print axioms ordered
end TwoChanges
