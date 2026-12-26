import Std

/- One budget per equally likely external draw. The functions below count
   the possible hits on D disjoint falls, and draws with positive charge. -/
namespace Saturation

def hit (D q : Nat) := min D (2^q - 1)

def active : List Nat → Nat
  | [] => 0
  | q :: qs => (if q = 0 then 0 else 1) + active qs

private theorem strictBelow {q j : Nat} (p : 0 < q) (h : q < j) :
    j * (2^q - 1) < q * (2^j - 1) := by
  induction j with
  | zero => omega
  | succ j ih =>
    have prev : j * (2^q - 1) ≤ q * (2^j - 1) := by
      by_cases e : q = j
      · subst j; exact Nat.le_refl _
      · exact Nat.le_of_lt (ih (by omega))
    have a := Nat.pow_le_pow_right (by decide : 0 < 2) (by omega : q ≤ j)
    have b := Nat.mul_le_mul_right (2^j) (show 1 ≤ q from p)
    rw [Nat.one_mul] at b
    have pos : 0 < 2^j := Nat.pow_pos (by decide)
    have step : 2^q - 1 < q * 2^j := by omega
    have eq : 2^(j+1) - 1 = (2^j - 1) + 2^j := by rw [Nat.pow_succ]; omega
    rw [eq, Nat.mul_add, Nat.succ_mul]
    exact Nat.add_lt_add_of_le_of_lt prev step

/-- A nonzero draw costs strictly more per possible hit unless it pays j. -/
theorem strictPrice (j q : Nat) (hj : 0 < j) (hq : 0 < q) (ne : q ≠ j) :
    j * hit (2^j-1) q < q * (2^j-1) := by
  unfold hit
  by_cases lo : q < j
  · exact Nat.lt_of_le_of_lt (Nat.mul_le_mul_left j (Nat.min_le_right _ _))
      (strictBelow hq lo)
  have pos : 0 < 2^j-1 := by
    have a := Nat.pow_le_pow_right (by decide : 0 < 2) hj
    simp only [Nat.pow_one] at a
    omega
  exact Nat.lt_of_le_of_lt (Nat.mul_le_mul_left j (Nat.min_le_left _ _))
    (Nat.mul_lt_mul_of_pos_right (by omega) pos)

theorem aggregate (j : Nat) (hj : 0 < j) (xs : List Nat) :
    let D := 2^j-1
    j * (xs.map (hit D)).sum ≤ xs.sum * D ∧
    (j * (xs.map (hit D)).sum = xs.sum * D → xs.sum = j * active xs) := by
  dsimp
  induction xs with
  | nil => simp [active]
  | cons q xs ih =>
    simp only [List.map_cons, List.sum_cons, Nat.mul_add, Nat.add_mul, active]
    by_cases z : q = 0
    · subst q
      simpa [hit] using ih
    by_cases e : q = j
    · subst q
      simpa [hit, Nat.ne_of_gt hj] using ih
    have step := strictPrice j q hj (by omega) e
    exact ⟨by omega, by omega⟩

/-- An advantage a/b forces exactly the same fraction of active draws
    on the saturated chain if the expected charge is at most (a/b) j. -/
theorem exact_mass (j a b : Nat) (hj : 0 < j) (hb : 0 < b) (xs : List Nat)
    (paid : b * xs.sum ≤ j * (a * xs.length))
    (hits : (a * xs.length) * (2^j - 1) ≤ b * (xs.map (hit (2^j-1))).sum) :
    b * active xs = a * xs.length := by
  let D := 2^j - 1
  have pos : 0 < D := by
    have h := Nat.pow_le_pow_right (by decide : 0 < 2) hj
    simp only [Nat.pow_one] at h
    unfold D
    omega
  obtain ⟨bound,only⟩ := aggregate j hj xs
  have a1 := Nat.mul_le_mul_right D paid
  have a2 := Nat.mul_le_mul_left j hits
  have chain : b * (xs.sum * D) ≤ b * (j * (xs.map (hit D)).sum) := by
    rw [← Nat.mul_assoc, Nat.mul_left_comm b j]
    exact Nat.le_trans a1 (by simpa only [Nat.mul_assoc] using a2)
  have same := Nat.le_antisymm bound (Nat.le_of_mul_le_mul_left chain hb)
  have lower : j * (a * xs.length) ≤ b * xs.sum := by
    apply Nat.le_of_mul_le_mul_right _ pos
    unfold D
    rw [Nat.mul_assoc j (a * xs.length), Nat.mul_assoc b xs.sum, ← same, Nat.mul_left_comm b j]
    exact a2
  have eq := Nat.le_antisymm paid lower
  rw [only same, Nat.mul_left_comm b j] at eq
  exact Nat.eq_of_mul_eq_mul_left hj eq

private theorem nondiv (t : Nat) : 2^t % 3 ≠ 0 := by
  induction t with
  | zero => decide
  | succ t ih => rw [Nat.pow_succ]; omega

theorem no_fair_third (j t : Nat) (hj : 0 < j) (xs : List Nat)
    (fair : xs.length = 2^t) (paid : 3 * xs.sum ≤ j * xs.length)
    (hits : xs.length * (2^j - 1) ≤ 3 * (xs.map (hit (2^j-1))).sum) : False := by
  have eq := exact_mass j 1 3 hj (by decide) xs (by simpa using paid) (by simpa using hits)
  rw [Nat.one_mul, fair] at eq
  have h := nondiv t
  omega

#print axioms strictPrice
#print axioms exact_mass
#print axioms no_fair_third
end Saturation
