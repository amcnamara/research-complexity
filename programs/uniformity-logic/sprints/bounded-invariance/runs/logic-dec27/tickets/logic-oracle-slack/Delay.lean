import Std.Tactic

/-! Integer step counts. No continuous approximation or asymptotic
rounding is used in the degree-101 comparison. -/

namespace SlackDelay

def R : Nat → Nat → Nat
  | 0, _ => 1
  | j+1, x => 3 + 2*x + x*R j x

def F (D t : Nat) := 7 + 2*t + R D (t+6)

theorem upper (D x : Nat) (big : 6 ≤ x) : R D x + 3 ≤ 4*x^D := by
  induction D with
  | zero => simp [R]
  | succ j ih =>
    have h := Nat.mul_le_mul_left x ih
    rw [Nat.mul_add, Nat.mul_comm x 3, Nat.mul_comm x (4*x^j),
        Nat.mul_assoc 4, ← Nat.pow_succ] at h
    rw [R]
    change x * R j x + 3*x ≤ 4*x^(j+1) at h
    omega

theorem lower (D x : Nat) : x^D ≤ R D x := by
  induction D with
  | zero => simp [R]
  | succ j ih =>
    have h := Nat.mul_le_mul_left x ih
    rw [Nat.pow_succ, Nat.mul_comm (x^j), R]
    omega

theorem increment (j x : Nat) :
    R (j+1) x + (j+1)*x^j ≤ R (j+1) (x+1) := by
  induction j with
  | zero => simp [R]; omega
  | succ j ih =>
    have rise := Nat.mul_le_mul_left x ih
    rw [Nat.mul_add, Nat.mul_comm x ((j+1)*x^j),
        Nat.mul_assoc (j+1), ← Nat.pow_succ] at rise
    have keep := Nat.le_trans (Nat.pow_le_pow_left (Nat.le_succ x) (j+1))
      (lower (j+1) (x+1))
    change x*R (j+1) x + (j+1)*x^(j+1) ≤ x*R (j+1) (x+1) at rise
    change 3+2*x+x*R (j+1) x + (j+1+1)*x^(j+1) ≤
      3+2*(x+1)+(x+1)*R (j+1) (x+1)
    rw [Nat.add_mul x 1, Nat.one_mul,
        Nat.add_mul (j+1) 1, Nat.one_mul]
    omega

theorem bound (j n : Nat) : F (j+1) n ≤ 6*(n+6)^(j+1) := by
  have h := upper (j+1) (n+6) (by omega)
  have p := Nat.pow_le_pow_right (by omega : n+6 > 0)
    (show 1 ≤ j+1 by omega)
  rw [Nat.pow_one] at p
  unfold F
  omega

theorem gap (j n : Nat) :
    F (j+1) n + (j+1)*(n+6)^j ≤ F (j+1) (n+1) := by
  have h := increment j (n+6)
  unfold F
  rw [show n+1+6 = n+6+1 by omega]
  omega

theorem monotone (j : Nat) {t n : Nat} (h : t ≤ n) :
    F (j+1) t ≤ F (j+1) n := by
  obtain ⟨k,rfl⟩ := Nat.exists_eq_add_of_le h
  induction k with
  | zero => exact Nat.le_refl _
  | succ k ih =>
    have hg := gap j (t+k)
    rw [← Nat.add_assoc]
    omega

/-- Margin for either finite polarity. The infinite case remains empty. -/
def Outside (D n N radius : Nat) : Prop :=
  (∀ t, t ≤ n → F D t + radius < N) ∧
  (∀ t, n < t → N + radius < F D t)

theorem margins {j n N r : Nat} (left : F (j+1) n + r < N)
    (right : N + r < F (j+1) n + (j+1)*(n+6)^j) :
    Outside (j+1) n N r := by
  constructor
  · intro t ht
    exact Nat.lt_of_le_of_lt (Nat.add_le_add_right (monotone j ht) r) left
  · intro t ht
    exact Nat.lt_of_lt_of_le right
      (Nat.le_trans (gap j n) (monotone j (Nat.succ_le_of_lt ht)))

def N₁ (n : Nat) := F 101 n + 12*(n+6)^100

theorem size (n : Nat) : N₁ n ≤ 8*(n+6)^101 := by
  have hi := bound 100 n
  have h := Nat.mul_le_mul_left ((n+6)^100) (by omega : 6 ≤ n+6)
  rw [Nat.mul_comm _ 6, ← Nat.pow_succ] at h
  change 6*(n+6)^100 ≤ (n+6)^101 at h
  change F 101 n ≤ 6*(n+6)^101 at hi
  unfold N₁
  omega

-- The exponents of x in the comparison are 9999 and 10000.
set_option exponentiation.threshold 10000 in
theorem root (n : Nat) : (N₁ n)^99 ≤ (8*(n+6)^100)^100 := by
  apply Nat.le_trans (Nat.pow_le_pow_left (size n) 99)
  rw [Nat.mul_pow, Nat.mul_pow, ← Nat.pow_mul, ← Nat.pow_mul]
  have pos : 0 < n+6 := Nat.succ_pos _
  have h₁ := Nat.pow_le_pow_right (by decide : 0 < 8) (by decide : 99 ≤ 100)
  have h₂ := Nat.pow_le_pow_right pos (by decide : 101*99 ≤ 100*100)
  exact Nat.mul_le_mul h₁ h₂

theorem exact (n r : Nat) (ceil : ∀ y : Nat, (N₁ n)^99 ≤ y^100 → r ≤ y) :
    Outside 101 n (N₁ n) r := by
  have hr := ceil _ (root n)
  have pos := Nat.pow_pos (n := 100) (by omega : 0 < n+6)
  apply margins (j := 100) <;> unfold N₁ <;> rw [show 100+1 = 101 by decide] <;> omega

/-! The finite degree choice in criterion.md. Write j = a+4, so
D = a+3. The good length Y need not itself be a query length. -/

theorem transfer {x Y p a sY : Nat} (pos : 0 < x) (p2 : 2 ≤ p)
    (index : 5*p ≤ a+4) (cap : Y < x^(a+5))
    (save : sY^p ≤ Y^(p-1)) :
    sY ≤ x^a := by
  have exp : (a+5)*(p-1) ≤ a*p := by
    rw [Nat.mul_sub_left_distrib, Nat.add_mul, Nat.mul_one]
    omega
  have pre := Nat.le_trans save (Nat.pow_le_pow_left (Nat.le_of_lt cap) (p-1))
  rw [← Nat.pow_mul] at pre
  have finish := Nat.le_trans pre (Nat.pow_le_pow_right pos exp)
  rw [Nat.pow_mul] at finish
  exact Nat.le_of_not_gt fun h =>
    (Nat.not_lt_of_ge finish) (Nat.pow_lt_pow_left h (by omega))

def probe (a n : Nat) := F (a+3) n + (n+6)^(a+2)

theorem probe_bounds (a n : Nat) (big : 7 ≤ n+6) :
    1 ≤ probe a n ∧ probe a n ≤ (n+6)^(a+4) := by
  have h : F (a+3) n ≤ 6*(n+6)^(a+3) := bound (a+2) n
  have le := Nat.pow_le_pow_right (by omega : n+6 > 0)
    (show a+2 ≤ a+3 by omega)
  have mul := Nat.mul_le_mul_left ((n+6)^(a+3)) big
  rw [Nat.mul_comm _ 7, ← Nat.pow_succ] at mul
  change 7*(n+6)^(a+3) ≤ (n+6)^(a+4) at mul
  have pos : 0 < (n+6)^(a+2) := Nat.pow_pos (by omega)
  unfold probe
  omega

theorem before_good {p a n Y C : Nat} (s : Nat → Nat)
    (reg : ∀ v, 1 ≤ v → v ≤ Y → s v ≤ C*(1+s Y))
    (big : 7 ≤ n+6) (room : 2*C < (n+6)^2)
    (p2 : 2 ≤ p) (index : 5*p ≤ a+4)
    (lo : (n+6)^(a+4) ≤ Y) (hi : Y < (n+6)^(a+5))
    (save : (s Y)^p ≤ Y^(p-1)) :
    s (probe a n) < (n+6)^(a+2) := by
  have atY := transfer (by omega) p2 index hi save
  have pos : 0 < (n+6)^a := Nat.pow_pos (by omega)
  have pb := probe_bounds a n big
  have slope := reg _ pb.1 (Nat.le_trans pb.2 lo)
  calc
    _ ≤ _ := slope
    _ ≤ C * (2 * (n+6)^a) := Nat.mul_le_mul_left _ (by omega)
    _ = (2*C) * (n+6)^a := by ac_rfl
    _ < (n+6)^2 * (n+6)^a := Nat.mul_lt_mul_of_pos_right room pos
    _ = _ := by rw [← Nat.pow_add, Nat.add_comm 2 a]

theorem probe_safe {a n r : Nat} (safe : r < (n+6)^(a+2)) :
    Outside (a+3) n (probe a n) r := by
  apply margins (j := a+2)
  · exact Nat.add_lt_add_left safe _
  · have room := Nat.mul_le_mul_right ((n+6)^(a+2)) (by omega : 2 ≤ a+2+1)
    unfold probe
    change F (a+3) n + (n+6)^(a+2) + r <
      F (a+3) n + (a+2+1)*(n+6)^(a+2)
    omega

theorem locate {x Y : Nat} (big : 1 < x) (lo : 1 ≤ Y) (u : Nat)
    (high : Y ≤ x^u) : ∃ j, j ≤ u ∧ x^j ≤ Y ∧ Y < x^(j+1) := by
  induction u with
  | zero =>
    rw [Nat.pow_zero] at high
    exact ⟨0, Nat.le_refl _, lo, by rw [Nat.pow_one]; omega⟩
  | succ u ih =>
    by_cases under : Y ≤ x^u
    · obtain ⟨j,le,rest⟩ := ih under
      exact ⟨j, by omega, rest⟩
    · by_cases below : Y < x^(u+1)
      · exact ⟨u, by omega, Nat.le_of_not_ge under, below⟩
      · exact ⟨u+1, Nat.le_refl _, Nat.le_of_not_gt below, Nat.lt_of_le_of_lt high
          (Nat.pow_lt_pow_of_lt big (Nat.lt_succ_self _))⟩

theorem finite_choice {p n Y C u : Nat} (s : Nat → Nat)
    (reg : ∀ v, 1 ≤ v → v ≤ Y → s v ≤ C*(1+s Y))
    (big : 7 ≤ n+6) (room : 2*C < (n+6)^2)
    (p2 : 2 ≤ p) (lo : (n+6)^(5*p) ≤ Y) (hi : Y ≤ (n+6)^u)
    (save : (s Y)^p ≤ Y^(p-1)) :
    ∃ a, 5*p ≤ a+4 ∧ a+4 ≤ u ∧ s (probe a n) < (n+6)^(a+2) ∧
      Outside (a+3) n (probe a n) (s (probe a n)) := by
  have ypos := Nat.lt_of_lt_of_le (Nat.pow_pos (by omega)) lo
  obtain ⟨j,small,left,right⟩ := locate (by omega) ypos u hi
  have lower_index : 5*p ≤ j := by
    apply Nat.le_of_not_gt
    intro bad
    have h := Nat.pow_le_pow_right (by omega : n+6 > 0)
      (show j+1 ≤ 5*p by omega)
    omega
  let a := j-4
  have h : a+4 = j := by unfold a; omega
  have l : (n+6)^(a+4) ≤ Y := by rw [h]; exact left
  have r : Y < (n+6)^(a+5) := by rw [show a+5 = j+1 by omega]; exact right
  have margin := before_good s reg big room p2 (by omega) l r save
  exact ⟨a, by omega, by omega, margin, probe_safe margin⟩

end SlackDelay

#print axioms SlackDelay.increment
#print axioms SlackDelay.bound
#print axioms SlackDelay.gap
#print axioms SlackDelay.root
#print axioms SlackDelay.exact
#print axioms SlackDelay.before_good
#print axioms SlackDelay.probe_safe
#print axioms SlackDelay.finite_choice
