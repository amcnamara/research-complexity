import Std

namespace HistoryCut

/-- Counting without a finiteness library. Remove the value of the last index. -/
private theorem count (n r : Nat) (f : Nat → Nat)
    (small : ∀ i, i < r → f i < n)
    (inj : ∀ i j, i < r → j < r → f i = f j → i = j) : r ≤ n := by
  induction n generalizing r f with
  | zero =>
    by_cases h : r = 0
    · omega
    have := small 0 (by omega)
    omega
  | succ n ih =>
    cases r with
    | zero => omega
    | succ r =>
      have ne (i : Nat) (hi : i < r) : f i ≠ f r := by
        intro eq
        have := inj i r (by omega) (by omega) eq
        omega
      apply Nat.succ_le_succ
      apply ih r (fun i => if f i < f r then f i else f i - 1)
      · intro i hi
        have := small i (by omega)
        have := small r (by omega)
        have := ne i hi
        split <;> omega
      · intro i j hi hj he
        apply inj i j (by omega) (by omega)
        have := ne i hi
        have := ne j hj
        split at he <;> split at he <;> omega

abbrev Word := Nat → Bool

/-- Trailing head still has g prefix positions to read, ending at cut k.
    A leading sentinel makes the length recoverable. -/
def save (x : Word) (k : Nat) : Nat → Nat
  | 0 => 1
  | g+1 => 2 * save x k g + (x (k-g)).toNat

theorem save_range (x : Word) (k g : Nat) :
    1 ≤ save x k g ∧ save x k g < 2^(g+1) := by
  induction g with
  | zero => simp [save]
  | succ g ih =>
    have := Bool.toNat_le (x (k-g))
    rw [save, Nat.pow_succ']
    omega

theorem recover {x y : Word} {k g h : Nat} (eq : save x k g = save y k h) :
    g = h ∧ ∀ u, u < g → x (k-u) = y (k-u) := by
  induction g generalizing h with
  | zero =>
    cases h with
    | zero => simp
    | succ h =>
      have := save_range y k h
      rw [save, save] at eq
      omega
  | succ g ih =>
    cases h with
    | zero =>
      have := save_range x k g
      rw [save, save] at eq
      omega
    | succ h =>
      rw [save, save] at eq
      have := Bool.toNat_le (x (k-g))
      have := Bool.toNat_le (y (k-h))
      obtain ⟨rfl, old⟩ := ih (h := h) (by omega)
      refine ⟨rfl, ?_⟩
      intro u hu
      by_cases a : u < g
      · exact old _ a
      have uu : u = g := by omega
      subst u
      cases hx : x (k-g) <;> cases hy : y (k-g) <;>
        simp [hx, hy] at eq ⊢ <;> omega

private theorem pair_lt {i r n x : Nat} (hi : i < r) (hx : x < n) :
    i*n + x < r*n := by
  have a := Nat.mul_le_mul_right n hi
  rw [Nat.succ_mul] at a
  omega

private theorem unpair {i j n x y : Nat} (hx : x < n) (hy : y < n)
    (he : i*n + x = j*n + y) : i = j ∧ x = y := by
  have e : i = j := by
    by_cases lt : i < j
    · have := pair_lt lt hx
      omega
    by_cases gt : j < i
    · have := pair_lt gt hy
      omega
    omega
  subst j
  omega

structure Msg where
  cut : Nat
  state : Nat
  side : Nat
  data : Nat

def Msg.valid (z : Msg) (m Q d : Nat) : Prop :=
  z.cut < m+1 ∧ z.state < Q+1 ∧ z.side < 2 ∧ z.data < 2^(d+1)

def Msg.code (z : Msg) (Q d : Nat) :=
  ((z.cut*(Q+1)+z.state)*2+z.side)*2^(d+1) + z.data

def bound (m Q d : Nat) := (m+1)*(Q+1)*2*2^(d+1)

theorem msg_bound {z : Msg} {m Q d : Nat} (a : z.valid m Q d) :
    z.code Q d < bound m Q d :=
  pair_lt (pair_lt (pair_lt a.1 a.2.1) a.2.2.1) a.2.2.2

theorem same_msg {z v : Msg} {m Q d : Nat} (a : z.valid m Q d) (b : v.valid m Q d)
    (e : z.code Q d = v.code Q d) : z = v := by
  obtain ⟨e₁, data⟩ := unpair a.2.2.2 b.2.2.2 e
  obtain ⟨e₂, side⟩ := unpair a.2.2.1 b.2.2.1 e₁
  obtain ⟨cut, state⟩ := unpair a.2.1 b.2.1 e₂
  cases z
  cases v
  simp_all

/-- Bits at positions 1..m. The left and right markers have separate codes. -/
def symbol (x : Word) (m u : Nat) : Nat :=
  if u = 0 then 2 else if u > m then 3 else (x u).toNat

def joinAt (k : Nat) (x y : Word) : Word := fun i => if i ≤ k then x i else y i

inductive Action (Q : Nat)
  | yes
  | no
  | go (t : Fin Q) (a b : Bool)

abbrev Machine (Q : Nat) := Fin Q → Nat → Nat → Action Q

structure Config (Q : Nat) where
  st : Fin Q
  a : Nat
  b : Nat

variable {Q : Nat}

def observe (A : Machine Q) (x : Word) (m : Nat) (v : Config Q) :=
  A v.st (symbol x m v.a) (symbol x m v.b)

def move (v : Config Q) (t : Fin Q) (a b : Bool) : Config Q :=
  ⟨t, v.a+a.toNat, v.b+b.toNat⟩

def close (v : Config Q) (m d : Nat) : Prop :=
  max v.a v.b ≤ m+1 ∧ max v.a v.b ≤ min v.a v.b + d

/-- A finite accepting computation respecting the two marker and gap bounds. -/
inductive Accept (A : Machine Q) (x : Word) (m d : Nat) : Config Q → Prop
  | stop {v} (lim : close v m d) (h : observe A x m v = .yes) : Accept A x m d v
  | step {v t a b} (lim : close v m d) (h : observe A x m v = .go t a b)
      (run : Accept A x m d (move v t a b)) : Accept A x m d v

variable {A : Machine Q} {m d k : Nat} {x y : Word} {v : Config Q}

private theorem read_eq (a : x v.a = y v.a) (b : x v.b = y v.b) :
    observe A x m v = observe A y m v := by
  simp [observe, symbol, a, b]

/-- After a cut the machine can only observe positions at or to the right
    of the current trailing head. -/
theorem transport (ok : Accept A x m d v)
    (same : ∀ u, min v.a v.b ≤ u → x u = y u) : Accept A y m d v := by
  induction ok with
  | @stop v lim h =>
    apply Accept.stop lim
    rw [← read_eq (same v.a (by omega)) (same v.b (by omega)), h]
  | @step v t a b lim h _ ih =>
    refine Accept.step (t := t) (a := a) (b := b) lim ?_ (ih ?_)
    · rw [← read_eq (same v.a (by omega)) (same v.b (by omega)), h]
    · intro u hu
      apply same
      simp only [move] at hu
      omega

def record (x : Word) (k : Nat) (v : Config Q) : Msg :=
  ⟨k, v.st.val, if v.a ≤ v.b then 0 else 1, save x k (k+1-min v.a v.b)⟩

/-- The unused state Q signals acceptance wholly within the prefix. -/
def compatible (A : Machine Q) (m d : Nat) (y : Word) (z : Msg) : Prop :=
  z.state = Q ∨ ∃ w : Config Q, max w.a w.b = z.cut+1 ∧
    record y z.cut w = z ∧ Accept A y m d w

/-- On a truncated input, include even the configuration just reached
    by a final move onto the right marker. -/
inductive Reaches (A : Machine Q) (x : Word) (k : Nat) : Config Q → Config Q → Prop
  | here {u} : Reaches A x k u u
  | step {u t a b w} (h : observe A x k u = .go t a b)
      (rest : Reaches A x k (move u t a b) w) : Reaches A x k u w

def safe (A : Machine Q) (x : Word) (k e : Nat) (u : Config Q) :=
  ∀ w, Reaches A x k u w → close w k e

variable {K e : Nat}

def certificate (A : Machine Q) (m d K e k : Nat) (x : Word) (v : Config Q) : Prop :=
  ∃ z : Msg, z.valid K Q e ∧ z.cut = k ∧ compatible A m d x z ∧
    ∀ y, compatible A m d y z → Accept A (joinAt k x y) m d v

private theorem equal_positions {w : Config Q}
    (u : max v.a v.b = k+1) (p : max w.a w.b = k+1)
    (e : record y k w = record x k v) :
    w = v ∧ ∀ i, min v.a v.b ≤ i → y i = joinAt k x y i := by
  have side := congrArg Msg.side e
  have state : w.st = v.st := Fin.ext (congrArg Msg.state e)
  have data := congrArg Msg.data e
  simp only [record] at data side
  obtain ⟨length, agreement⟩ := recover data
  have ea : w.a = v.a := by split at side <;> split at side <;> omega
  have eb : w.b = v.b := by split at side <;> split at side <;> omega
  have eq : w = v := by
    cases w
    cases v
    simp_all
  refine ⟨eq, ?_⟩
  intro i hi
  unfold joinAt
  split
  · have := agreement (k-i) (by omega)
    rwa [show k - (k-i) = i by omega] at this
  · rfl

private theorem crossing (hk : k ≤ K) (start : max v.a v.b = k+1)
    (lim : close v k e) (ok : Accept A x m d v) : certificate A m d K e k x v := by
  refine ⟨record x k v, ?_, rfl, Or.inr ⟨v, start, rfl, ok⟩, ?_⟩
  · have small : k+1-min v.a v.b ≤ e := by unfold close at lim; omega
    refine ⟨Nat.lt_succ_of_le hk, Nat.lt_succ_of_lt v.st.isLt, ?_, ?_⟩
    · simp only [record]
      split <;> omega
    · exact Nat.lt_of_lt_of_le (save_range _ _ _).2
        (Nat.pow_le_pow_right (by decide) (Nat.succ_le_succ small))
  · rintro y (bad | ⟨w, p, e, tail⟩)
    · exact False.elim ((Nat.ne_of_lt v.st.isLt) bad)
    · obtain ⟨rfl, after⟩ := equal_positions start p e
      exact transport tail after

private theorem before (y : Word) (old : max v.a v.b ≤ k) :
    observe A (joinAt k x y) m v = observe A x m v := by
  apply read_eq
  · simp [joinAt, show v.a ≤ k by omega]
  · simp [joinAt, show v.b ≤ k by omega]

private theorem truncated (hk : k ≤ m) (old : max v.a v.b ≤ k) :
    observe A x k v = observe A x m v := by
  have a : v.a ≤ k := by omega
  have b : v.b ≤ k := by omega
  simp [observe, symbol, Nat.not_lt_of_le a, Nat.not_lt_of_le b,
        Nat.not_lt_of_le (Nat.le_trans a hk), Nat.not_lt_of_le (Nat.le_trans b hk)]

/-- Stop before the cut or record the first move into its suffix. -/
theorem extract (hk : k ≤ m) (paid : k ≤ K) (ok : Accept A x m d v)
    (pos : max v.a v.b ≤ k+1) (cap : safe A x k e v) : certificate A m d K e k x v := by
  induction ok with
  | @stop v lim h =>
    by_cases now : max v.a v.b = k+1
    · exact crossing paid now (cap _ .here) (.stop lim h)
    have old : max v.a v.b ≤ k := by omega
    refine ⟨⟨k,Q,0,0⟩, ?_, rfl, Or.inl rfl, ?_⟩
    · exact ⟨Nat.lt_succ_of_le paid, Nat.lt_succ_self _, Nat.zero_lt_succ _, Nat.pow_pos (by decide)⟩
    · intro y _
      exact .stop lim ((before y old).trans h)
  | @step v t a b lim h run ih =>
    by_cases now : max v.a v.b = k+1
    · exact crossing paid now (cap _ .here) (.step lim h run)
    have old : max v.a v.b ≤ k := by omega
    have next : max (move v t a b).a (move v t a b).b ≤ k+1 := by
      have := Bool.toNat_le a
      have := Bool.toNat_le b
      unfold move
      simp only
      omega
    have cap' : safe A x k e (move v t a b) := by
      intro w reach
      exact cap w (.step ((truncated hk old).trans h) reach)
    obtain ⟨z, valid, cut, good, replay⟩ := ih next cap'
    refine ⟨z, valid, cut, good, ?_⟩
    intro y hy
    exact .step lim ((before y old).trans h) (replay y hy)

/-- A family of accepted words cut at possibly different offsets. Whenever
    offsets coincide, the prefix of i joined to the suffix of j can be
    accepted within the gap bound only if i = j. Use only the truncated
    prefix bounds K and e in the conclusion, independent of m and d. -/
theorem splice_count {N : Nat} (start : Fin Q) (words : Nat → Word) (cuts : Nat → Nat)
    (inside : ∀ i, i < N → cuts i ≤ m)
    (paid : ∀ i, i < N → cuts i ≤ K)
    (cap : ∀ i, i < N → safe A (words i) (cuts i) e ⟨start,0,0⟩)
    (diagonal : ∀ i, i < N → Accept A (words i) m d ⟨start,0,0⟩)
    (separate : ∀ i j, i < N → j < N → cuts i = cuts j →
      Accept A (joinAt (cuts i) (words i) (words j)) m d ⟨start,0,0⟩ → i = j) :
    N ≤ bound K Q e := by
  have exists_msg (i : Nat) : ∃ z : Msg, i < N → z.valid K Q e ∧ z.cut = cuts i ∧
      compatible A m d (words i) z ∧ ∀ y, compatible A m d y z →
        Accept A (joinAt (cuts i) (words i) y) m d ⟨start,0,0⟩ := by
    by_cases hi : i < N
    · obtain ⟨z, a⟩ := extract (inside i hi) (paid i hi) (diagonal i hi) (by simp) (cap i hi)
      exact ⟨z, fun _ => a⟩
    · exact ⟨⟨0,0,0,0⟩, fun h => False.elim (hi h)⟩
  let f := fun i => Classical.choose (exists_msg i)
  have hf (i : Nat) := Classical.choose_spec (exists_msg i)
  apply count _ _ (fun i => (f i).code Q e)
  · intro i hi
    exact msg_bound (hf i hi).1
  · intro i j hi hj e
    obtain ⟨u, ci, _, replay⟩ := hf i hi
    obtain ⟨v', cj, ok, _⟩ := hf j hj
    have eq := same_msg u v' e
    rw [← eq] at cj ok
    exact separate i j hi hj (ci.symm.trans cj) (replay _ ok)

#print axioms recover
#print axioms transport
#print axioms extract
#print axioms splice_count
end HistoryCut

namespace HistoryCut

def bits (t : Nat) := (t+1).log2 + 1

private theorem upper (u : Nat) : u+2 ≤ 2^(bits u) := Nat.lt_log2_self

private theorem lower (u : Nat) : 2^(bits u) ≤ 2*(u+2) := by
  rw [bits, Nat.pow_succ']
  exact Nat.mul_le_mul_left _ (Nat.le_trans (Nat.log2_self_le (by omega)) (by omega))

private theorem overhead (x y : Nat) : x+y+1+(x^2+1) ≤ (x+(y+2))^2 := by
  rw [Nat.pow_two, Nat.pow_two, Nat.add_mul, Nat.mul_add, Nat.mul_add,
      Nat.mul_add, Nat.add_mul y 2, Nat.add_mul y 2, Nat.mul_add y]
  omega

theorem binary_cost (K Q : Nat) :
    bound K Q ((bits K)^2) ≤ 2^((bits K + (bits Q+2))^2) := by
  have k : K+1 ≤ 2^(bits K) := Nat.le_trans (by omega : K+1 ≤ K+2) (upper K)
  have s : Q+1 ≤ 2^(bits Q) := Nat.le_trans (by omega : Q+1 ≤ Q+2) (upper Q)
  apply Nat.le_trans _ (Nat.pow_le_pow_right (by decide : 0 < 2) (overhead (bits K) (bits Q)))
  rw [Nat.pow_add 2 (bits K + bits Q + 1) _, Nat.pow_succ 2 (bits K + bits Q),
      Nat.pow_add 2 (bits K) (bits Q)]
  exact Nat.mul_le_mul_right _ (Nat.mul_le_mul_right _ (Nat.mul_le_mul k s))

/-- Any rational b/a below or at the square-root threshold. The constant
    uses only the number of states Q, independently of the rational. -/
theorem degree {a b c Z t K Q : Nat}
    (rate : 2^(b^2) ≤ Z^(c*a^2))
    (fits : Z^(c*(bits t)^2) ≤ bound K Q ((bits K)^2)) :
    (t+2)^b ≤ ((K+2)*2^(bits Q+3))^a := by
  have comp : 2^((bits t*b)^2) ≤ 2^(((bits K + (bits Q+2))*a)^2) := by
    rw [Nat.mul_pow, Nat.mul_pow, Nat.mul_comm ((bits t)^2), Nat.pow_mul,
        Nat.pow_mul 2 _ (a^2)]
    have step := Nat.pow_le_pow_left rate ((bits t)^2)
    rw [← Nat.pow_mul Z, show c*a^2*(bits t)^2 = c*(bits t)^2*a^2 by ac_rfl,
        Nat.pow_mul Z _ (a^2)] at step
    exact Nat.le_trans step (Nat.pow_le_pow_left (Nat.le_trans fits (binary_cost K Q)) _)
  have le := (Nat.pow_le_pow_iff_right (by decide : 1 < 2)).mp comp
  have ex : bits t*b ≤ (bits K+(bits Q+2))*a := by
    by_cases h : bits t*b ≤ (bits K+(bits Q+2))*a
    · exact h
    have := Nat.pow_lt_pow_left (Nat.lt_of_not_ge h) (by decide : 2 ≠ 0)
    omega
  apply Nat.le_trans (Nat.pow_le_pow_left (upper t) b)
  rw [← Nat.pow_mul]
  apply Nat.le_trans (Nat.pow_le_pow_right (by decide) ex)
  rw [Nat.pow_mul, Nat.pow_add]
  apply Nat.pow_le_pow_left
  apply Nat.le_trans (Nat.mul_le_mul_right _ (lower K))
  rw [Nat.pow_succ' (m := 2) (n := bits Q+2)]
  exact Nat.le_of_eq (by ac_rfl)

#print axioms binary_cost
#print axioms degree
end HistoryCut
