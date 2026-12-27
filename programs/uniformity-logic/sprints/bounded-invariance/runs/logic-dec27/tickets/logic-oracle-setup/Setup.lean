import Std.Tactic

/-!
Finite diagonal at a single trial. Word codes are naturals, an inspector
through its cap is a finite query tree, and none denotes timeout. A
source with its nondeterministic choices fixed is another such tree.
The tree replay, list budget and fresh-word lemmas are reused from
logic-oracle-empty/Empty.lean at aaba142e6bd5d70ffab28385f9f78297d4e56960.
-/

namespace SetupClock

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


/-- The inspector paths and the selected accepting paths can share one
list. Only paths before the addition enter the budget. -/
theorem reserve (raw : Nat → Nat) (injective : ∀ x y, raw x = raw y → x = y)
    (m H T L : Nat) (inputs witnesses : List Nat)
    (ni : inputs.length ≤ m) (nw : witnesses.length ≤ H)
    (path : Nat → List Nat) (cost : ∀ i, (path i).length ≤ T)
    (room : (m+H)*T < L) :
    ∃ x, x < L ∧ ∀ i ∈ inputs ++ witnesses, raw x ∉ path i := by
  have count := flat_bound (inputs ++ witnesses) path T (fun i _ => cost i)
  have len : (inputs ++ witnesses).length ≤ m+H := by
    rw [List.length_append]
    omega
  obtain ⟨x, hx, fresh⟩ := fresh_word raw injective L _
    (Nat.lt_of_le_of_lt (Nat.le_trans count (Nat.mul_le_mul_right T len)) room)
  exact ⟨x, hx, fun i hi mem => fresh (List.mem_flatMap.mpr ⟨i, hi, mem⟩)⟩

abbrev Layers := List (List Nat)
def Stable (a b : Answers) (xs : List Nat) := ∀ q ∈ xs, a q = b q

/-- On this path every changed reply must be the new marker or in
allowed. The marker is unqueried by construction. -/
def Protected (a b : Answers) (mark : Nat) (allowed : List Nat) (t : Trial) : Prop :=
  mark ∉ t.path a ∧ ∀ q ∈ t.path a, a q ≠ b q → q = mark ∨ q ∈ allowed

theorem retained {a b : Answers} {mark : Nat} {allowed : List Nat}
    {t : Trial} (safe : Protected a b mark allowed t) (fixed : Stable a b allowed) :
    t.run a = t.run b := by
  apply replay
  intro q hq
  by_cases eq : a q = b q
  · exact eq
  rcases safe.2 q hq eq with raw | old
  · exact False.elim (safe.1 (raw ▸ hq))
  · exact fixed q old

/-- Only the selected accepting branch is required. Its answer at
the next completion implies that the corresponding summary is true.
All visible summary addresses are grouped from short to long. -/
def Witnesses (a b : Answers) (mark : Nat) (prev : List Nat) : Layers → Prop
  | [] => True
  | xs :: ls =>
    (∀ q ∈ xs, a q = true → ∃ t : Trial, t.run a = some true ∧
      (t.run b = some true → b q = true) ∧ Protected a b mark prev t) ∧
    Witnesses a b mark (prev ++ xs) ls

def weight (a : Answers) : List Nat → Nat
  | [] => 0
  | x :: xs => (a x).toNat + weight a xs

theorem weight_bound (a : Answers) (xs : List Nat) : weight a xs ≤ xs.length := by
  induction xs with
  | nil => simp [weight]
  | cons q xs ih => cases e : a q <;> simp [weight, e] <;> omega

theorem equal_weight {a b : Answers} {xs : List Nat} (fixed : Stable a b xs) :
    weight a xs = weight b xs := by
  induction xs with
  | nil => rfl
  | cons z zs iz =>
    rw [weight, weight, fixed z (by simp), iz (fun x hx => fixed x (by simp [hx]))]

theorem more_or_equal (a b : Answers) (xs : List Nat)
    (kept : ∀ q ∈ xs, a q = true → b q = true) :
    weight a xs < weight b xs ∨ Stable a b xs := by
  induction xs with
  | nil => simp [Stable]
  | cons q xs ih =>
    have h := kept q (by simp)
    have rest := ih (fun x hx => kept x (by simp [hx]))
    by_cases eq : a q = b q
    · rcases rest with inc | fixed
      · left
        rw [weight, weight, eq]
        omega
      · right
        intro x hx
        rcases List.mem_cons.mp hx with head | tail
        · exact head ▸ eq
        · exact fixed x tail
    · have gain : (a q).toNat < (b q).toNat := by
        cases ha : a q <;> cases hb : b q <;> simp_all
      left
      rw [weight, weight]
      rcases rest with inc | fixed
      · omega
      · have same := equal_weight fixed
        omega

def rank (H : Nat) (a : Answers) : Layers → Nat
  | [] => 0
  | xs :: ls => (H+1)^ls.length * weight a xs + rank H a ls

def Narrow (H : Nat) (ls : Layers) : Prop := ∀ xs ∈ ls, xs.length ≤ H

theorem rank_bound (H : Nat) (a : Answers) (ls : Layers) (n : Narrow H ls) :
    rank H a ls < (H+1)^ls.length := by
  induction ls with
  | nil => simp [rank]
  | cons xs ls ih =>
    have tail := ih (fun ys hy => n ys (by simp [hy]))
    have digit := Nat.le_trans (weight_bound a xs) (n xs (by simp))
    have bound := Nat.mul_le_mul_left ((H+1)^ls.length) digit
    rw [rank, List.length_cons, Nat.pow_succ, Nat.mul_succ]
    omega

/-- The first layer with a change gains at least one bit. Lower significance
digits may fall without limit other than their range. -/
theorem step {H mark : Nat} {a b : Answers} (ls : Layers) (prev : List Nat)
    (n : Narrow H ls) (wit : Witnesses a b mark prev ls) (same : Stable a b prev) :
    rank H a ls < rank H b ls ∨ Stable a b ls.flatten := by
  induction ls generalizing prev with
  | nil => simp [Stable]
  | cons xs ls ih =>
    have nn : Narrow H ls := fun ys hy => n ys (by simp [hy])
    have kept : ∀ q ∈ xs, a q = true → b q = true := by
      intro q hq bit
      obtain ⟨t, yes, sound, safe⟩ := wit.1 q hq bit
      exact sound ((retained safe same).symm.trans yes)
    rcases more_or_equal a b xs kept with inc | fixed
    · left
      have carry := Nat.mul_le_mul_left ((H+1)^ls.length)
        (show weight a xs + 1 ≤ weight b xs from inc)
      rw [Nat.mul_succ] at carry
      have lower := rank_bound H a ls nn
      rw [rank, rank]
      omega
    · have prev' : Stable a b (prev ++ xs) := by
        intro q hq
        exact (List.mem_append.mp hq).elim (same q) (fixed q)
      rcases ih _ nn wit.2 prev' with inc | tail
      · left
        rw [rank, rank, equal_weight fixed]
        omega
      · right
        intro q hq
        rw [List.flatten_cons] at hq
        exact (List.mem_append.mp hq).elim (fixed q) (tail q)

theorem equal_rank {H : Nat} {a b : Answers} {ls : Layers}
    (same : Stable a b ls.flatten) : rank H a ls = rank H b ls := by
  induction ls with
  | nil => rfl
  | cons xs ls ih =>
    rw [List.flatten_cons] at same
    have here : Stable a b xs := fun q hq => same q (List.mem_append.mpr (Or.inl hq))
    have there : Stable a b ls.flatten :=
      fun q hq => same q (List.mem_append.mpr (Or.inr hq))
    rw [rank, rank, equal_weight here, ih there]

/-- The first time in the post-addition completion of index j, counting
from zero, is 2*m - 3 - 4*j. The layer list stays fixed during the trial. -/
structure Chain where
  m : Nat
  w : Nat
  H : Nat
  ls : Layers
  narrow : Narrow H ls
  positive : 0 < w
  room : 4 * ((H+1)^ls.length * (2*w)) + 4 ≤ m
  oracle : Nat → Answers
  mark : Nat → Nat
  test : Nat → Trial
  selected : ∀ j, 4*(j+1)+4 ≤ m →
    Witnesses (oracle j) (oracle (j+1)) (mark j) [] ls
  protectedPath : ∀ j, 4*(j+1)+4 ≤ m → ∀ n, m ≤ n → n < 2*m →
    Protected (oracle j) (oracle (j+1)) (mark j) ls.flatten (test n)

namespace Chain

def val (C : Chain) (j : Nat) := rank C.H (C.oracle j) C.ls
def out (C : Chain) (j n : Nat) := (C.test n).run (C.oracle j)
def time (C : Chain) (j : Nat) := 2*C.m - 3 - 4*j

theorem next (C : Chain) (j : Nat) (valid : 4*(j+1)+4 ≤ C.m) :
    C.val j ≤ C.val (j+1) ∧ (C.val j = C.val (j+1) →
      ∀ n, C.m ≤ n → n < 2*C.m → C.out j n = C.out (j+1) n) := by
  rcases step C.ls [] C.narrow (C.selected j valid) (by simp [Stable]) with inc | fixed
  · change C.val j < C.val (j+1) at inc
    exact ⟨Nat.le_of_lt inc, fun eq => False.elim (Nat.ne_of_lt inc eq)⟩
  · exact ⟨Nat.le_of_eq (equal_rank fixed), fun _ n lo hi =>
      retained (C.protectedPath j valid n lo hi) fixed⟩

theorem span (C : Chain) (i j : Nat) (le : i ≤ j) (valid : 4*j+4 ≤ C.m) :
    C.val i ≤ C.val j ∧ (C.val i = C.val j →
      ∀ n, C.m ≤ n → n < 2*C.m → C.out i n = C.out j n) := by
  induction j with
  | zero =>
    have : i = 0 := by omega
    subst i
    simp
  | succ j ih =>
    by_cases eq : i = j+1
    · subst i
      simp
    obtain ⟨a, same⟩ := ih (by omega) (by omega)
    obtain ⟨b, more⟩ := C.next j valid
    exact ⟨Nat.le_trans a b, fun h n lo hi =>
      (same (by omega) n lo hi).trans (more (by omega) n lo hi)⟩

/-- Sampling the rank at strides of 2*w yields D+1 bounded values.
There must be two consecutive samples of the same value. -/
theorem plateau (C : Chain) :
    ∃ j, 4*(j+2*C.w)+4 ≤ C.m ∧ C.val j = C.val (j+2*C.w) := by
  let D := (C.H+1)^C.ls.length
  let stride := 2*C.w
  have cap : 4*(D*stride)+4 ≤ C.m := C.room
  apply Classical.byContradiction
  intro bad
  have grows : ∀ k, k ≤ D → k ≤ C.val (k*stride) := by
    intro k
    induction k with
    | zero => intro; omega
    | succ k ih =>
      intro h
      have last := Nat.mul_le_mul_right stride h
      have ok : 4*((k+1)*stride)+4 ≤ C.m := by omega
      rw [Nat.succ_mul k stride] at ok ⊢
      have le := (C.span (k*stride) (k*stride+stride) (by omega) ok).1
      have ne : C.val (k*stride) ≠ C.val (k*stride+stride) :=
        fun eq => bad ⟨_, ok, eq⟩
      have := ih (by omega)
      omega
  have bound : C.val (D*stride) < D := rank_bound _ _ _ C.narrow
  exact (Nat.not_lt_of_ge (grows D (by omega))) bound

def Wrong (C : Chain) : Prop :=
  ∃ j, 4*j+4 ≤ C.m ∧ ∃ n, C.m ≤ n ∧ n < 2*C.m ∧
    ∃ v, C.out j n = some v ∧ v ≠ decide (C.time j ≤ n)

def Slow (C : Chain) : Prop :=
  ∃ j, 4*j+4 ≤ C.m ∧ ∀ n, C.time j ≤ n+C.w → n ≤ C.time j+C.w →
    C.m ≤ n ∧ n < 2*C.m ∧ C.out j n = none

/-- One retained completion suffices, including for the entire timeout interval. -/
theorem diagonal (C : Chain) : C.Wrong ∨ C.Slow := by
  by_cases err : C.Wrong
  · exact Or.inl err
  right
  obtain ⟨j, ok, equal⟩ := C.plateau
  let mid := j+C.w
  let last := j+2*C.w
  have width := C.positive
  have ord : j ≤ mid ∧ mid ≤ last ∧ last = mid+C.w := by
    unfold mid last
    omega
  change 4*last+4 ≤ C.m at ok
  change C.val j = C.val last at equal
  have left := C.span j mid ord.1 (by omega)
  have right := C.span mid last ord.2.1 ok
  refine ⟨mid, by omega, ?_⟩
  intro n low high
  unfold time at low high
  have lo : C.m ≤ n := by omega
  have hi : n < 2*C.m := by omega
  refine ⟨lo, hi, ?_⟩
  have eq₁ := left.2 (by omega) n lo hi
  have eq₂ := right.2 (by omega) n lo hi
  cases h : C.out mid n with
  | none => rfl
  | some v =>
    exfalso
    apply err
    cases v with
    | false =>
      have yes : C.time last ≤ n := by unfold time; omega
      exact ⟨last, ok, n, lo, hi, false, eq₂.symm.trans h, by simp [yes]⟩
    | true =>
      have no : ¬ C.time j ≤ n := by unfold time; omega
      exact ⟨j, by omega, n, lo, hi, true, eq₁.trans h, by simp [no]⟩

end Chain

end SetupClock

#print axioms SetupClock.reserve
#print axioms SetupClock.step
#print axioms SetupClock.Chain.plateau
#print axioms SetupClock.Chain.diagonal
