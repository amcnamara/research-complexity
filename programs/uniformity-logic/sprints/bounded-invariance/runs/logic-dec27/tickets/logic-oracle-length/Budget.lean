import Std.Tactic

/-!
The logarithm of the observer's clock bounds all reachable padded answers.
The hypothesis 'thin F' is a lower limit, with no effectiveness assumption.
-/
namespace Budget

def thin (F : Nat → Nat) : Prop :=
  ∀ L M, ∃ x, M ≤ x ∧ L * F x < x

def growing (F : Nat → Nat) : Prop := ∀ x y, x ≤ y → F x ≤ F y

/-- One index e at most per term, two bits at each useful position. -/
def envelope (F : Nat → Nat) (x : Nat) : Nat :=
  if x = 0 then 0 else 2 * F (x/2) + envelope F (x/2)
termination_by x
decreasing_by omega

variable {F H : Nat → Nat}

theorem coarse (lin : ∀ x, F x ≤ 2*x) (x : Nat) : envelope F x ≤ 4*x := by
  induction x using Nat.strongRecOn with
  | ind x ih =>
    rw [envelope]
    split
    · omega
    · have := ih (x/2) (by omega)
      have l := lin (x/2)
      omega

theorem splitCost (lin : ∀ x, F x ≤ 2*x) (inc : growing F) (j x : Nat) :
    envelope F x ≤ (2*j)*F x + 4*(x/2^j) := by
  induction j generalizing x with
  | zero => simpa using coarse lin x
  | succ j ih =>
    rw [envelope]
    split
    · omega
    · have s := ih (x/2)
      rw [Nat.div_div_eq_div_mul,← Nat.pow_succ', Nat.succ_eq_add_one] at s
      have le := inc (x/2) x (by omega)
      have more := Nat.mul_le_mul_left (2*j) le
      rw [Nat.mul_succ, Nat.add_mul]
      omega

theorem thinCount (lin : ∀ x, F x ≤ 2*x) (inc : growing F)
    (bits : ∀ x, H x ≤ envelope F x) (sparse : thin F) : thin H := by
  intro L M
  let j := 8*L+1
  obtain ⟨x,m,hx⟩ := sparse (2*L*(2*j)) M
  have room : 8*L ≤ 2^j := Nat.le_trans (by unfold j; omega : 8*L ≤ j)
    (Nat.le_of_lt Nat.lt_two_pow_self)
  have tail := Nat.le_trans (Nat.mul_le_mul_right (x/2^j) room) (Nat.mul_div_le x (2^j))
  have pay := Nat.mul_le_mul_left (2*L) (Nat.le_trans (bits x) (splitCost lin inc j x))
  rw [Nat.mul_add,← Nat.mul_assoc, ← Nat.mul_assoc (2*L) 4,
      show 2*L*4 = 8*L by omega] at pay
  refine ⟨x,m,?_⟩
  rw [Nat.mul_assoc 2 L (H x)] at pay
  omega

def scale (D j n : Nat) := D * (2*n+1)^j

theorem crossing (f : Nat → Nat) (u x : Nat)
    (start : f u ≤ x) (unb : ∃ v, u ≤ v ∧ x < f v) :
    ∃ n, u ≤ n ∧ f n ≤ x ∧ x < f (n+1) := by
  obtain ⟨v,hv,top⟩ := unb
  obtain ⟨m,rfl⟩ := Nat.exists_eq_add_of_le hv
  induction m with
  | zero => exact False.elim (Nat.not_lt_of_le start top)
  | succ m ih =>
    by_cases ok : f (u+m) ≤ x
    · exact ⟨u+m,by omega,ok,top⟩
    · exact ih (by omega) (by omega)

theorem cheapScale (inc : growing H) (sparse : thin H)
    (D j K N : Nat) (pos : 0 < D) (branch : j = 1 ∨ j = 2) :
    ∃ n, N ≤ n ∧ K * H (scale D j n) < n^j := by
  let u := N+1
  obtain ⟨x,lo,small⟩ := sparse ((25*D)*K) (scale D j u)
  have unb : ∃ v, u ≤ v ∧ x < scale D j v := by
    let v := u+x+1
    refine ⟨v,by unfold v; omega,?_⟩
    have e : 2*v+1 ≤ (2*v+1)^j :=
      by simpa using Nat.pow_le_pow_right (n := 2*v+1) (i := 1) (j := j) (by unfold v; omega) (by omega)
    exact Nat.lt_of_lt_of_le (show x < 2*v+1 by unfold v; omega)
      (Nat.le_trans e (Nat.le_mul_of_pos_left _ pos))
  obtain ⟨n,nlo,a,b⟩ := crossing _ _ _ lo unb
  have npos : 1 ≤ n := by unfold u at nlo; omega
  have hi : scale D j (n+1) ≤ 25*D*n^j := by
    unfold scale
    have p := Nat.pow_le_pow_left (show 2*(n+1)+1 ≤ 5*n by omega) j
    rw [Nat.mul_pow] at p
    have five : 5^j ≤ 25 := by rcases branch with rfl|rfl <;> decide
    have l := Nat.mul_le_mul_left D (Nat.le_trans p (Nat.mul_le_mul_right _ five))
    rwa [← Nat.mul_assoc D 25, Nat.mul_comm D 25] at l
  have cheap := Nat.lt_of_le_of_lt
    (Nat.mul_le_mul_left _ (inc _ _ a)) (Nat.lt_trans small (Nat.lt_of_lt_of_le b hi))
  rw [Nat.mul_assoc] at cheap
  exact ⟨n,by unfold u at nlo; omega,Nat.lt_of_mul_lt_mul_left cheap⟩

/-- n, n+1, ..., n+t-1. Drop h/q bits rounded up, and allow variable-length advice. -/
def divUp (h q : Nat) := (h+(q-1))/q

def values (n : Nat) : Nat → Nat
  | 0 => 0
  | t+1 => values n t + (n+t)

def lists (n q : Nat) : Nat → Nat
  | 0 => 0
  | t+1 => lists n q t + (n+t+1-divUp (n+t) q)

theorem ceilCost (h q : Nat) (pos : 0 < q) :
    q*(h+1-divUp h q)+h ≤ q*(h+1) := by
  have p := Nat.div_add_mod (h+(q-1)) q
  have s := Nat.mod_lt (h+(q-1)) pos
  have a : h ≤ q*h := Nat.le_mul_of_pos_left _ pos
  unfold divUp
  rw [Nat.mul_sub,Nat.mul_succ q h]
  omega

theorem bounds (n t : Nat) :
    n*t ≤ values n t ∧ values n t ≤ (n+t)*t := by
  induction t with
  | zero => simp [values]
  | succ t ih =>
    rw [values,Nat.mul_succ,Nat.mul_succ,← Nat.add_assoc n t 1, Nat.succ_mul]
    omega

theorem sumAdvice (n q t : Nat) (pos : 0 < q) :
    q * lists n q t + values n t ≤ q * values n t + q*t := by
  induction t with
  | zero => simp [values, lists]
  | succ t ih =>
    have h := ceilCost (n+t) q pos
    rw [Nat.mul_succ] at h
    rw [lists,values,Nat.mul_add q (lists n q t),Nat.mul_add q (values n t),Nat.mul_succ q t]
    omega

theorem missing (n q h : Nat) (pos : 0 < q) (big : 2*q ≤ n)
    (room : 2*q*h < n^2) : h + lists n q (n+1) < values n (n+1) := by
  have a := sumAdvice n q (n+1) pos
  have lo := (bounds n (n+1)).1
  have b := Nat.mul_le_mul_right (n+1) big
  rw [Nat.pow_two,Nat.mul_assoc] at room
  rw [Nat.mul_assoc] at b
  rw [Nat.mul_succ n n] at lo b
  apply Nat.lt_of_mul_lt_mul_left (a := q)
  rw [Nat.mul_add]
  omega

theorem cubic (n : Nat) (big : 10 ≤ n) : n^3 ≤ 2^n := by
  obtain ⟨t,rfl⟩ := Nat.exists_eq_add_of_le big
  clear big
  induction t with
  | zero => decide
  | succ t ih =>
    let m := 10+t
    change (m+1)^3 ≤ 2^(m+1)
    change m^3 ≤ 2^m at ih
    have a := Nat.pow_le_pow_left (show 5*(m+1) ≤ 6*m by unfold m; omega) 3
    rw [Nat.mul_pow,Nat.mul_pow 6 m] at a
    rw [show 5^3 = 125 by decide,show 6^3 = 216 by decide] at a
    rw [Nat.pow_succ 2 m]
    omega

theorem probes (n D j p v : Nat) (branch : j = 1 ∨ j = 2)
    (big : 10+9*D ≤ n) (miss : p < v) (bound : v ≤ (n+(n+1))*(n+1)) :
    2^p * ((n+1) * 2^(scale D j n)) < 2^(2^n) := by
  have x : (2*n+1)^j ≤ 9*n^2 := by
    have a := Nat.pow_le_pow_right (n := 2*n+1) (i := j) (j := 2)
      (by omega) (by omega)
    have b := Nat.pow_le_pow_left (show 2*n+1 ≤ 3*n by omega) 2
    rw [Nat.mul_pow] at b
    exact Nat.le_trans a b
  have small : scale D j n ≤ 9*D*n^2 := by
    unfold scale
    have l := Nat.mul_le_mul_left D x
    rwa [← Nat.mul_assoc D 9,Nat.mul_comm D 9] at l
  have m : v ≤ 6*n^2 := by
    have a := Nat.mul_le_mul (show n+(n+1) ≤ 3*n by omega) (show n+1 ≤ 2*n by omega)
    exact Nat.le_trans bound (by
      rw [show 6 = 3*2 by decide, Nat.pow_two]
      exact Nat.le_trans a (Nat.le_of_eq (by ac_rfl)))
  have high := Nat.mul_le_mul_right (n^2) big
  rw [Nat.add_mul,← Nat.pow_succ'] at high
  change _ ≤ n^3 at high
  have l : n+1 ≤ 2*n^2 := by
    have s := Nat.mul_le_mul_right n (show 1 ≤ n by omega)
    rw [Nat.one_mul,← Nat.pow_two] at s
    omega
  have bd := cubic n (by omega)
  have pad := Nat.mul_le_mul_left (2^p) (Nat.mul_le_mul_right (2^(scale D j n))
    (Nat.le_of_lt (Nat.lt_two_pow_self (n := n+1))))
  rw [← Nat.pow_add,← Nat.pow_add] at pad
  exact Nat.lt_of_le_of_lt pad (Nat.pow_lt_pow_of_lt (by decide) (by omega))

def room (H : Nat → Nat) (D j n S B : Nat) : Prop :=
  let p := H (scale D j n) + B
  2^p < 2^S ∧ 2^p * ((n+1) * 2^(scale D j n)) < 2^(2^n)

/-- The two budget premises of the adaptive tree argument at arbitrarily
    late blocks. The same H and the same hypotheses serve both clocks. -/
theorem both (lin : ∀ x, F x ≤ 2*x) (inc : growing F)
    (bits : ∀ x, H x ≤ envelope F x) (order : growing H) (sparse : thin F)
    (D q N : Nat) (pos : 0 < D) (qpos : 0 < q) :
    (∃ n, N ≤ n ∧ room H D 1 n (n+1) 0) ∧
    (∃ n, N ≤ n ∧ room H D 2 n (values n (n+1)) (lists n q (n+1))) := by
  have small := thinCount lin inc bits sparse
  constructor
  · obtain ⟨n,big,cheap⟩ := cheapScale order small D 1 1 (N+10+9*D) pos (.inl rfl)
    rw [Nat.one_mul, Nat.pow_one] at cheap
    have miss : H (scale D 1 n) + 0 < n+1 := by omega
    refine ⟨n,by omega,Nat.pow_lt_pow_of_lt (by decide) miss,
      probes _ _ _ _ _ (.inl rfl) (by omega) miss ?_⟩
    exact Nat.le_mul_of_pos_left _ (by omega)
  · obtain ⟨n,big,cheap⟩ := cheapScale order small D 2 (2*q) (N+10+9*D+2*q)
      pos (.inr rfl)
    have miss := missing n q _ qpos (by omega) cheap
    exact ⟨n,by omega,Nat.pow_lt_pow_of_lt (by decide) miss,
      probes _ _ _ _ _ (.inr rfl) (by omega) miss (bounds n (n+1)).2⟩

/-- The optional polynomial raw field still exceeds all probes. -/
theorem short (n D j p v g : Nat) (branch : j = 1 ∨ j = 2)
    (miss : p < v) (bound : v ≤ 2*(n+1)^2) (large : 4*D+3 ≤ g) :
    2^p * ((n+1) * 2^(scale D j n)) < 2^((n+1)^2*g) := by
  have small : scale D j n ≤ 4*D*(n+1)^2 := by
    have a := Nat.pow_le_pow_right (n := 2*n+1) (i := j) (j := 2)
      (by omega) (by omega)
    have b := Nat.pow_le_pow_left (show 2*n+1 ≤ 2*(n+1) by omega) 2
    rw [Nat.mul_pow] at b
    have c := Nat.mul_le_mul_left D (Nat.le_trans a b)
    unfold scale
    rwa [← Nat.mul_assoc, Nat.mul_comm D (2^2)] at c
  have cap := Nat.mul_le_mul_left ((n+1)^2) large
  rw [Nat.mul_comm _ (4*D+3),Nat.add_mul] at cap
  have l : n ≤ (n+1)^2 := by
    rw [Nat.pow_two]
    exact Nat.le_trans (Nat.le_succ n) (Nat.le_mul_of_pos_left _ (by omega))
  have pad := Nat.mul_le_mul_left (2^p) (Nat.mul_le_mul_right (2^(scale D j n))
    (Nat.lt_two_pow_self (n := n)))
  rw [← Nat.pow_add,← Nat.pow_add] at pad
  exact Nat.lt_of_le_of_lt pad (Nat.pow_lt_pow_of_lt (by decide) (by omega))

/-- On square arguments, the width sum W and the count A at the other
    scale give F. A genuinely sublinear A preserves the lower limit. -/
theorem squares (W A : Nat → Nat) (eq : ∀ m, F (m^2) = W m + A (m^2))
    (width : ∀ L N, ∃ m, N ≤ m ∧ L * W m < m^2)
    (second : ∀ L, ∃ n, ∀ k, n ≤ k → L * A k ≤ k) : thin F := by
  intro L M
  obtain ⟨n,hn⟩ := second (2*L)
  obtain ⟨m,big,b⟩ := width (2*L) (n+M+1)
  have l : m ≤ m^2 := by
    rw [Nat.pow_two]; exact Nat.le_mul_of_pos_left _ (by omega)
  have a := hn (m^2) (by omega)
  refine ⟨m^2,by omega,?_⟩
  rw [eq,Nat.mul_add]
  rw [Nat.mul_assoc] at a b
  omega

def multiplier (h n J : Nat) := 1 + (h+n+1)/J

/-- Integer advice rule using the actual address count h, total width J
    and target size S on the chosen interval. -/
theorem savings (h n J S : Nat) (pos : 0 < J) (fit : multiplier h n J * J ≤ S) :
    h + (S+(n+1)-multiplier h n J * J) < S := by
  have l := Nat.div_add_mod (h+n+1) J
  have r := Nat.mod_lt (h+n+1) pos
  rw [Nat.mul_comm J] at l
  unfold multiplier at *
  rw [Nat.add_mul, Nat.one_mul] at fit ⊢
  omega

theorem bounded (h n J C : Nat) (pos : 0 < J) (price : h+n+1 ≤ C*J) :
    multiplier h n J ≤ C+1 := by
  have a := Nat.le_trans (Nat.div_mul_le_self (h+n+1) J) price
  have b := Nat.le_of_mul_le_mul_right a pos
  unfold multiplier; omega

#print axioms squares
#print axioms savings
#print axioms bounded
#print axioms short
#print axioms thinCount
#print axioms cheapScale
#print axioms both
end Budget
