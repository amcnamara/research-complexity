import Std.Tactic

/-!
Counting monotone summary rows and forcing a common slow interval.
The model uses a finite adaptive query tree for each capped trial.
Word codes are natural numbers. "none" means no verdict before the cap.
-/

namespace EmptyClock

def address (k i : Nat) := 4 * (2^k + i) + 1

theorem address_bounds {k i : Nat} (ok : 2^i ≤ k) :
    2^k < address k i ∧ address k i < 4 * 2^(k+1) := by
  have ii : i < 2^i := Nat.lt_two_pow_self
  have kk : k < 2^k := Nat.lt_two_pow_self
  unfold address
  rw [Nat.pow_succ]
  omega

theorem earlier {k i l j : Nat} (ok : 2^i ≤ k) (lt : k < l) :
    address k i < address l j := by
  have a := (address_bounds ok).2
  have b := Nat.pow_le_pow_right (by decide : 0 < 2) (show k+1 ≤ l from lt)
  unfold address at *
  omega

theorem address_unique {k i l j : Nat} (ok : 2^i ≤ k) (ok' : 2^j ≤ l)
    (eq : address k i = address l j) : k = l ∧ i = j := by
  rcases Nat.lt_trichotomy k l with small | same | big
  · exact False.elim ((Nat.ne_of_lt (earlier ok small)) eq)
  · subst l
    unfold address at eq
    omega
  · exact False.elim ((Nat.ne_of_lt (earlier ok' big)) eq.symm)

/-- A reachable address lies in the finite table, whose level positions
are numbered k-1 starting at zero. -/
theorem visible_table {k i r : Nat} (ok : 2^i ≤ k)
    (cost : address k i ≤ 2^(2^(2*r))) :
    1 ≤ k ∧ k ≤ 2^(2*r) ∧ i < 2*r+1 := by
  have small := (address_bounds ok).1
  have h : k ≤ 2^(2*r) :=
    (Nat.pow_le_pow_iff_right (by decide : 1 < 2)).mp (by omega)
  have index := (Nat.pow_le_pow_iff_right (by decide : 1 < 2)).mp (Nat.le_trans ok h)
  have : 0 < 2^i := Nat.pow_pos (by decide)
  omega

/-- A monotone through predicate can straddle at most one dyadic block. -/
theorem one_exception (acc : Nat → Prop)
    (mono : ∀ i j, i ≤ j → acc i → acc j)
    (k l : Nat) (lo : ¬ acc (2^k)) (hi : acc (2^(k+1)))
    (lo' : ¬ acc (2^l)) (hi' : acc (2^(l+1))) : k = l := by
  rcases Nat.lt_trichotomy k l with lt | eq | gt
  · exact False.elim (lo' (mono _ _ (Nat.pow_le_pow_right (by decide) lt) hi))
  · exact eq
  · exact False.elim (lo (mono _ _ (Nat.pow_le_pow_right (by decide) gt) hi'))

abbrev Row := Nat → Bool
abbrev Table := Nat → Row
def MonotoneRow (b : Row) : Prop := ∀ i j, i ≤ j → b i = true → b j = true

/-- First true position among k bits, using k if no position is true.
Zeros can be prefixed for levels not yet available to the source. -/
def cut (b : Row) : Nat → Nat
  | 0 => 0
  | k + 1 => if b k then cut b k else k + 1

theorem cut_bound (b : Row) (k : Nat) : cut b k ≤ k := by
  induction k with
  | zero => exact Nat.le_refl 0
  | succ k ih =>
    rw [cut]
    split <;> omega

theorem cut_spec {b : Row} (mono : MonotoneRow b) {k j : Nat} (hj : j < k) :
    b j = true ↔ cut b k ≤ j := by
  induction k with
  | zero => omega
  | succ k ih =>
    rw [cut]
    split
    next h =>
      by_cases eq : j = k
      · subst j
        exact iff_of_true h (cut_bound b k)
      · exact ih (by omega)
    next h =>
      constructor
      · intro ok
        exact False.elim (h (mono j k (by omega) ok))
      · intro bad
        omega

def code (r : Table) (k : Nat) : Nat → Nat
  | 0 => 0
  | h + 1 => code r k h + (k+1)^h * cut (r h) k

theorem code_bound (r : Table) (k h : Nat) : code r k h < (k+1)^h := by
  induction h with
  | zero => simp [code]
  | succ h ih =>
    have le := Nat.mul_le_mul_left ((k+1)^h) (cut_bound (r h) k)
    rw [code, Nat.pow_succ, Nat.mul_succ]
    omega

theorem unique_digit {a b c x y : Nat} (ha : a < c) (hb : b < c)
    (eq : a + c*x = b + c*y) : a = b ∧ x = y := by
  rcases Nat.lt_trichotomy x y with lt | same | gt
  · have h := Nat.mul_le_mul_left c (show x+1 ≤ y by omega)
    rw [Nat.mul_succ] at h
    omega
  · subst y
    omega
  · have h := Nat.mul_le_mul_left c (show y+1 ≤ x by omega)
    rw [Nat.mul_succ] at h
    omega

theorem same_table {a b : Table} {k h : Nat}
    (ma : ∀ i, MonotoneRow (a i)) (mb : ∀ i, MonotoneRow (b i))
    (eq : code a k h = code b k h) :
    ∀ i j, i < h → j < k → a i j = b i j := by
  induction h with
  | zero => intros; omega
  | succ h ih =>
    rw [code, code] at eq
    obtain ⟨small, digit⟩ := unique_digit (code_bound a k h) (code_bound b k h) eq
    intro i j hi hj
    by_cases last : i = h
    · subst i
      have equiv : a h j = true ↔ b h j = true := by
        rw [cut_spec (ma h) hj, cut_spec (mb h) hj, digit]
      cases h₁ : a h j <;> cases h₂ : b h j <;> simp_all
    · exact ih small i j (by omega) hj

/-- Read a bit using only the packed numeric pattern. -/
def represented (k h a i j : Nat) : Prop :=
  ∃ r : Table, (∀ u, MonotoneRow (r u)) ∧ code r k h = a ∧ r i j = true

theorem decode {r : Table} {k h : Nat} (mono : ∀ i, MonotoneRow (r i)) :
    ∀ i j, i < h → j < k → (represented k h (code r k h) i j ↔ r i j = true) := by
  intro i j hi hj
  constructor
  · rintro ⟨s, ms, eq, bit⟩
    rwa [← same_table ms mono eq i j hi hj]
  · exact fun bit => ⟨r, mono, rfl, bit⟩

theorem pattern_budget (r : Nat) :
    (2^(2*r)+1)^(2*r+1) ≤ (2:Nat)^((2*r+1)^2) := by
  rw [show (2*r+1)^2 = (2*r+1)*(2*r+1) by rw [Nat.pow_two], Nat.pow_mul 2 (2*r+1) (2*r+1)]
  apply Nat.pow_le_pow_left
  have h : 0 < (2:Nat)^(2*r) := Nat.pow_pos (by decide)
  rw [Nat.pow_succ]
  omega

theorem filter_sizes (xs : List Nat) (p : Nat → Bool) :
    (xs.filter p).length + (xs.filter (fun x => !(p x))).length = xs.length := by
  induction xs with
  | nil => rfl
  | cons a xs ih =>
    cases ha : p a <;> simp [List.filter, ha] <;> omega

/-- One pattern has more than b representatives, in the original order. -/
theorem crowded (f : Nat → Nat) (xs : List Nat) (D b : Nat)
    (bound : ∀ x ∈ xs, f x < D) (many : D*b < xs.length) :
    ∃ ys : List Nat, ys.Sublist xs ∧ b < ys.length ∧ ∃ c, ∀ y ∈ ys, f y = c := by
  induction D generalizing xs with
  | zero =>
    cases xs with
    | nil => simp at many
    | cons x xs => exact False.elim (Nat.not_lt_zero _ (bound x (by simp)))
  | succ D ih =>
    let p := fun x => decide (f x = D)
    by_cases big : b < (xs.filter p).length
    · refine ⟨_, List.filter_sublist, big, D, ?_⟩
      intro y hy
      exact of_decide_eq_true (List.mem_filter.mp hy).2
    · have sizes := filter_sizes xs p
      rw [Nat.succ_mul] at many
      have smaller : D*b < (xs.filter (fun x => !(p x))).length := by omega
      have bound' : ∀ x ∈ xs.filter (fun x => !(p x)), f x < D := by
        intro x hx
        obtain ⟨hmem, hne⟩ := List.mem_filter.mp hx
        have := bound x hmem
        simp [p] at hne
        omega
      obtain ⟨ys, hs, hl, c, hc⟩ := ih _ bound' smaller
      exact ⟨ys, hs.trans List.filter_sublist, hl, c, hc⟩

def Gap (a b : Nat) := a + 4 ≤ b

theorem spacing {xs : List Nat} (sep : xs.Pairwise Gap) (i j : Nat)
    (hi : i < xs.length) (hj : j < xs.length) (le : i ≤ j) :
    xs[i] + 4 * (j - i) ≤ xs[j] := by
  induction j with
  | zero =>
    have : i = 0 := by omega
    subst i
    simp
  | succ j ih =>
    by_cases same : i = j+1
    · subst i
      simp
    · have h := ih (by omega) (by omega)
      have g := List.pairwise_iff_getElem.mp sep j (j+1) (by omega) hj (by omega)
      unfold Gap at g
      omega

abbrev Answers := Nat → Bool

inductive Trial where
  | done (result : Option Bool)
  | ask (word : Nat) (yes no : Trial)

def Trial.run (a : Answers) : Trial → Option Bool
  | .done result => result
  | .ask q y n => if a q then y.run a else n.run a

def Trial.path (a : Answers) : Trial → List Nat
  | .done _ => []
  | .ask q y n => q :: (if a q then y.path a else n.path a)

theorem replay (t : Trial) (a b : Answers)
    (same : ∀ q ∈ t.path a, a q = b q) : t.run a = t.run b := by
  induction t with
  | done => rfl
  | ask q y n iy ino =>
    have h := same q (by simp [Trial.path])
    cases ha : a q with
    | true =>
      simp [Trial.run, ← h, ha]
      exact iy (fun p hp => same p (by simp [Trial.path, ha, hp]))
    | false =>
      simp [Trial.run, ← h, ha]
      exact ino (fun p hp => same p (by simp [Trial.path, ha, hp]))

theorem flat_bound (xs : List Nat) (path : Nat → List Nat) (T : Nat)
    (budget : ∀ x ∈ xs, (path x).length ≤ T) :
    (xs.flatMap path).length ≤ xs.length*T := by
  induction xs with
  | nil => simp
  | cons x xs ih =>
    have one := budget x (by simp)
    have rest := ih (fun y hy => budget y (by simp [hy]))
    rw [List.flatMap_cons, List.length_append, List.length_cons, Nat.succ_mul]
    omega

/-- The possible raw words at one length are distinct. Repeated probes
are allowed in forbidden and count against the budget. -/
theorem fresh_word (raw : Nat → Nat) (injective : ∀ x y, raw x = raw y → x = y)
    (m : Nat) (forbidden : List Nat) (enough : forbidden.length < m) :
    ∃ x, x < m ∧ raw x ∉ forbidden := by
  induction m generalizing forbidden with
  | zero => omega
  | succ n ih =>
    by_cases used : raw n ∈ forbidden
    · have pos : 0 < forbidden.length := by
        apply List.length_pos_iff.mpr
        intro empty
        rw [empty] at used
        contradiction
      have small := List.length_erase_of_mem used
      obtain ⟨x, hx, unseen⟩ := ih (forbidden.erase (raw n)) (by omega)
      have ne : raw x ≠ raw n := fun eq => Nat.ne_of_lt hx (injective x n eq)
      exact ⟨x, by omega, fun mem => unseen ((List.mem_erase_of_ne ne).mpr mem)⟩
    · exact ⟨n, by omega, used⟩

/-- A block has a candidate world for each first time and each of L
payloads. In a world the only possible discrepancy from the simulation
with its actual summary table, on affordable words, is its raw marker.
The first-time interpretation and the cost model are supplied by the
machine construction. Values of unused payloads are immaterial. -/
structure Block where
  m : Nat
  w : Nat
  T : Nat
  D : Nat
  K : Nat
  H : Nat
  L : Nat
  times : List Nat
  inside : ∀ t ∈ times, m ≤ t ∧ t < 2*m
  separated : times.Pairwise Gap
  width : 0 < w
  many : D*(2*w) < times.length
  room : m*(D*T) < L
  patterns : (K+1)^H ≤ D
  size : Nat → Nat
  raw : Nat → Nat → Nat
  inj : ∀ t, ∀ x y, raw t x = raw t y → x = y
  test : Nat → Trial
  sim : Nat → Answers
  paid : ∀ n a, m ≤ n → n < 2*m → a < D → ((test n).path (sim a)).length ≤ T
  visible : ∀ n a, m ≤ n → n < 2*m → a < D →
    ∀ q ∈ (test n).path (sim a), size q ≤ T
  world : Nat → Nat → Answers
  rows : Nat → Nat → Table
  mono : ∀ t ∈ times, ∀ p, p < L → ∀ i, MonotoneRow (rows t p i)
  agree : ∀ t ∈ times, ∀ p, p < L → ∀ a, a < D →
    (∀ i j, i < H → j < K → (represented K H a i j ↔ rows t p i j = true)) →
    ∀ q, size q ≤ T → q ≠ raw t p → sim a q = world t p q

def probes (B : Block) : List Nat :=
  (List.range B.m).flatMap fun j =>
    (List.range B.D).flatMap fun a => (B.test (B.m+j)).path (B.sim a)

theorem probe_count (B : Block) : (probes B).length < B.L := by
  apply Nat.lt_of_le_of_lt _ B.room
  unfold probes
  have aux : ∀ j ∈ List.range B.m,
      ((List.range B.D).flatMap fun a => (B.test (B.m+j)).path (B.sim a)).length
        ≤ B.D * B.T := by
    intro j hj
    have hj' := List.mem_range.mp hj
    have h := flat_bound (List.range B.D)
      (fun a => (B.test (B.m+j)).path (B.sim a)) B.T
      (fun a ha => B.paid _ a (by omega) (by omega) (List.mem_range.mp ha))
    simpa using h
  simpa using flat_bound (List.range B.m)
    (fun j => (List.range B.D).flatMap fun a => (B.test (B.m+j)).path (B.sim a))
    (B.D * B.T) aux

/-- Fix unseen payloads at all lengths before looking for a large class
of worlds with the same summary pattern. -/
theorem reserve (B : Block) :
    ∃ pay : Nat → Nat, ∀ t, pay t < B.L ∧ B.raw t (pay t) ∉ probes B :=
  Classical.skolem.mp (fun t => fresh_word (B.raw t) (B.inj t) _ _ (probe_count B))

def color (B : Block) (pay : Nat → Nat) (t : Nat) :=
  code (B.rows t (pay t)) B.K B.H

theorem color_lt (B : Block) (pay : Nat → Nat) (t : Nat) : color B pay t < B.D :=
  Nat.lt_of_lt_of_le (code_bound _ _ _) B.patterns

theorem hidden (B : Block) (pay : Nat → Nat)
    (fresh : ∀ t, pay t < B.L ∧ B.raw t (pay t) ∉ probes B)
    (t : Nat) (ht : t ∈ B.times) (n : Nat) (lo : B.m ≤ n) (hi : n < 2*B.m) :
    (B.test n).run (B.world t (pay t)) = (B.test n).run (B.sim (color B pay t)) := by
  symm
  apply replay
  intro q hq
  have len := B.visible n _ lo hi (color_lt B pay t) q hq
  have mono := B.mono _ ht _ (fresh t).1
  apply B.agree t ht (pay t) (fresh t).1 _ (color_lt B pay t) (decode mono) q len
  intro marker
  apply (fresh t).2
  rw [← marker]
  apply List.mem_flatMap.mpr
  refine ⟨n-B.m, List.mem_range.mpr (by omega), ?_⟩
  apply List.mem_flatMap.mpr
  refine ⟨color B pay t, List.mem_range.mpr (color_lt B pay t), ?_⟩
  rwa [show B.m + (n-B.m) = n by omega]

def Wrong (B : Block) : Prop :=
  ∃ t ∈ B.times, ∃ p, p < B.L ∧ ∃ n, B.m ≤ n ∧ n < 2*B.m ∧
    ∃ v, (B.test n).run (B.world t p) = some v ∧ v ≠ decide (t ≤ n)

def Slow (B : Block) : Prop :=
  ∃ t ∈ B.times, ∃ p, p < B.L ∧ ∀ n, t ≤ n + B.w → n ≤ t + B.w →
    B.m ≤ n ∧ n < 2*B.m ∧ (B.test n).run (B.world t p) = none

/-- A finite diagonal alternative. Either we can commit a wrong
completion or we can commit one with timeouts throughout a two-sided
interval about the true first acceptance time. -/
theorem diagonal (B : Block) : Wrong B ∨ Slow B := by
  by_cases error : Wrong B
  · exact Or.inl error
  right
  obtain ⟨pay, fresh⟩ := reserve B
  obtain ⟨ys, sub, long, c, same⟩ :=
    crowded (color B pay) B.times B.D (2*B.w) (fun t _ => color_lt B pay t) B.many
  have sep := B.separated.sublist sub
  have pos := B.width
  have h0 : 0 < ys.length := by omega
  have hw : B.w < ys.length := by omega
  let left := ys[0]
  let mid := ys[B.w]
  let last := ys[2*B.w]
  have ml : left ∈ ys := List.getElem_mem h0
  have mm : mid ∈ ys := List.getElem_mem hw
  have mr : last ∈ ys := List.getElem_mem long
  have before : left + 4*B.w ≤ mid := by
    simpa [left, mid] using spacing sep 0 B.w h0 hw (by omega)
  have after : mid + 4*B.w ≤ last := by
    have s := spacing sep B.w (2*B.w) hw long (by omega)
    rwa [show 2*B.w - B.w = B.w by omega] at s
  have first := B.inside _ (sub.subset ml)
  have final := B.inside _ (sub.subset mr)
  refine ⟨mid, sub.subset mm, pay mid, (fresh mid).1, ?_⟩
  intro n hn hn'
  have lo : B.m ≤ n := by omega
  have hi : n < 2*B.m := by omega
  refine ⟨lo, hi, ?_⟩
  have eq : ∀ t ∈ ys, (B.test n).run (B.world t (pay t)) = (B.test n).run (B.sim c) := by
    intro t ht
    rw [hidden B pay fresh t (sub.subset ht) n lo hi, same t ht]
  rw [eq mid mm]
  cases h : (B.test n).run (B.sim c) with
  | none => rfl
  | some v =>
    exfalso
    apply error
    cases v with
    | false =>
      refine ⟨left, sub.subset ml, pay left, (fresh left).1, n, lo, hi,
        false, (eq left ml).trans h, ?_⟩
      simp [show left ≤ n by omega]
    | true =>
      refine ⟨last, sub.subset mr, pay last, (fresh last).1, n, lo, hi,
        true, (eq last mr).trans h, ?_⟩
      simp [show ¬last ≤ n by omega]

end EmptyClock

#print axioms EmptyClock.address_unique
#print axioms EmptyClock.visible_table
#print axioms EmptyClock.one_exception
#print axioms EmptyClock.same_table
#print axioms EmptyClock.pattern_budget
#print axioms EmptyClock.probe_count
#print axioms EmptyClock.diagonal
