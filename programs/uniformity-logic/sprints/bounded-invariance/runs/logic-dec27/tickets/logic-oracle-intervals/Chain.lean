import Std.Tactic

/-! Count changes across n edges of n+1 successive trials.
    A positive bit can be lost only on an edge where a lower level changes.
    A boundary may reset every bit of the current level simultaneously. -/

namespace IntervalChain

abbrev Event := Nat → Prop
abbrev Signal := Nat → Bool

noncomputable def hit (p : Prop) : Nat := by
  classical exact if p then 1 else 0

noncomputable def count (p : Event) : Nat → Nat
  | 0 => 0
  | n + 1 => count p n + hit (p n)

def persists (n : Nat) (p : Event) (b : Signal) : Prop :=
  ∀ i, i < n → ¬ p i → b i = true → b (i + 1) = true

/- A finite tree fixes the nondeterministic choices. Query replies can
   still determine every later probe. The shape follows the earlier
   Diagonal.lean in logic-proof-prescribed. -/
inductive Tree (Q α : Type) where
  | leaf (a : α)
  | probe (x : Q) (k : Bool → Tree Q α)

variable {Q α : Type}

def value (a : Q → Bool) : Tree Q α → α
  | .leaf z => z
  | .probe x k => value a (k (a x))

def asked (a : Q → Bool) : Tree Q α → List Q
  | .leaf _ => []
  | .probe x k => x :: asked a (k (a x))

theorem replay (a b : Q → Bool) (t : Tree Q α) (fresh : Q)
    (avoid : fresh ∉ asked a t)
    (other : ∀ x ∈ asked a t, x ≠ fresh → a x = b x) :
    value a t = value b t := by
  induction t with
  | leaf => rfl
  | probe x k ih =>
    have head : a x = b x := other x (by simp [asked]) (by
      intro eq
      apply avoid
      simp [asked, eq])
    simp only [value, ← head]
    apply ih
    · intro h
      exact avoid (by simp [asked, h])
    · intro y hy
      exact other y (by simp [asked, hy])

/-- Only the old positive row needs a chosen certificate. No other
    branch has any restriction on probing the new raw address. -/
theorem positivePath (n : Nat) (p : Event) (b : Signal) (a : Nat → Q → Bool)
    (fresh : Nat → Q) (eligible : Tree Q Bool → Prop)
    (sound : ∀ i t, eligible t → value (a i) t = true → b i = true)
    (chosen : ∀ i, i < n → b i = true → ∃ t, eligible t ∧ value (a i) t = true ∧
      fresh i ∉ asked (a i) t ∧
      (¬ p i → ∀ x ∈ asked (a i) t, x ≠ fresh i → a i x = a (i+1) x)) :
    persists n p b := by
  intro i hi idle yes
  obtain ⟨t, ok, accept, avoid, other⟩ := chosen i hi yes
  apply sound (i+1) t ok
  rw [← replay _ _ t _ avoid (other idle)]
  exact accept

#print axioms replay
#print axioms positivePath

def extra (p : Event) (b : Signal) (i : Nat) : Prop :=
  ¬ p i ∧ b i ≠ b (i + 1)

theorem charge (n : Nat) (p : Event) (b : Signal) (h : persists n p b) :
    count (extra p b) n + (b 0).toNat ≤ count p n + (b n).toNat := by
  induction n with
  | zero => simp [count]
  | succ n ih =>
    have prev := ih (fun i hi => h i (by omega))
    have step := h n (by omega)
    rw [count, count]
    have delta : hit (extra p b n) + (b n).toNat ≤ hit (p n) + (b (n + 1)).toNat := by
      by_cases mark : p n
      · cases left : b n <;> cases right : b (n + 1) <;>
          simp [hit, extra, mark, left, right]
      · specialize step mark
        cases left : b n <;> cases right : b (n + 1) <;>
          simp [hit, extra, mark, left, right] at step ⊢
    omega

theorem cover (n : Nat) (p r s : Event) (h : ∀ i, s i → p i ∨ r i) :
    count s n ≤ count p n + count r n := by
  induction n with
  | zero => simp [count]
  | succ n ih =>
    rw [count, count, count]
    have step : hit (s n) ≤ hit (p n) + hit (r n) := by
      by_cases hs : s n
      · rcases h n hs with hp | hr
        · simp [hit, hs, hp]
        · simp [hit, hs, hr]
      · simp [hit, hs]
    omega

def extend (p : Event) (bs : List Signal) (i : Nat) : Prop :=
  p i ∨ ∃ b ∈ bs, b i ≠ b (i + 1)

theorem oneLevel (n : Nat) (p : Event) (bs : List Signal)
    (h : ∀ b ∈ bs, persists n p b) :
    count (extend p bs) n + 1 ≤ (count p n + 1) * (bs.length + 1) := by
  induction bs with
  | nil =>
    have eq : extend p [] = p := by
      funext i
      simp [extend]
    simp [eq]
  | cons b bs ih =>
    have prev := ih (fun c hc => h c (by simp [hc]))
    have single := charge n p b (h b (by simp))
    have bound : (b n).toNat ≤ 1 := by cases b n <;> decide
    have both : count (extend p (b :: bs)) n ≤
        count (extend p bs) n + count (extra p b) n := by
      apply cover
      intro i hi
      by_cases hp : p i
      · exact .inl (.inl hp)
      rcases hi with h0 | ⟨c, hc, ne⟩
      · exact (hp h0).elim
      rcases List.mem_cons.mp hc with eq | hm
      · subst c
        exact .inr ⟨hp, ne⟩
      · exact .inl (.inr ⟨c, hm, ne⟩)
    rw [List.length_cons, Nat.mul_succ]
    omega

def total (p : Event) : List (List Signal) → Event
  | [] => p
  | bs :: rest => total (extend p bs) rest

def admissible (n : Nat) (p : Event) : List (List Signal) → Prop
  | [] => True
  | bs :: rest => (∀ b ∈ bs, persists n p b) ∧ admissible n (extend p bs) rest

def splits : List (List Signal) → Nat
  | [] => 1
  | bs :: rest => (bs.length + 1) * splits rest

theorem runs (n : Nat) (p : Event) (levels : List (List Signal))
    (h : admissible n p levels) :
    count (total p levels) n + 1 ≤ (count p n + 1) * splits levels := by
  induction levels generalizing p with
  | nil => simp [total, splits]
  | cons bs rest ih =>
    obtain ⟨good, more⟩ := h
    rw [total, splits, ← Nat.mul_assoc]
    exact Nat.le_trans (ih _ more) (Nat.mul_le_mul_right _ (oneLevel n p bs good))

theorem powerBound (R : Nat) (levels : List (List Signal))
    (width : ∀ bs ∈ levels, bs.length ≤ R) : splits levels ≤ (R+1)^levels.length := by
  induction levels with
  | nil => simp [splits]
  | cons bs rest ih =>
    rw [splits, List.length_cons, Nat.pow_succ, Nat.mul_comm (bs.length + 1)]
    exact Nat.mul_le_mul (ih (fun b hb => width b (by simp [hb])))
      (Nat.succ_le_succ (width bs (by simp)))

def never : Event := fun _ => False

theorem countNever (n : Nat) : count never n = 0 := by
  induction n with
  | zero => rfl
  | succ n ih => simp [count, hit, never] at ih ⊢ <;> exact ih

theorem countEvery (n : Nat) (p : Event) (all : ∀ i, i < n → p i) :
    count p n = n := by
  induction n with
  | zero => rfl
  | succ n ih =>
    have before := ih (fun i hi => all i (by omega))
    simp [count, hit, before, all n (by omega)]

/-- Output type can include malformed answers or timeouts. -/
theorem error {α : Type} (n : Nat) (levels : List (List Signal))
    (ok : admissible n never levels)
    (out wanted : Nat → α)
    (same : ∀ i, i < n → ¬ total never levels i → out i = out (i+1))
    (diff : ∀ i, i < n → wanted i ≠ wanted (i+1))
    (small : splits levels < n+1) :
    ∃ i, i ≤ n ∧ out i ≠ wanted i := by
  apply Classical.byContradiction
  intro no
  have exactAt : ∀ i, i ≤ n → out i = wanted i := by
    intro i hi
    exact Classical.byContradiction fun h => no ⟨i, hi, h⟩
  have every : ∀ i, i < n → total never levels i := by
    intro i hi
    apply Classical.byContradiction
    intro idle
    apply diff i hi
    rw [← exactAt i (by omega), ← exactAt (i+1) hi, same i hi idle]
  have r := runs n never levels ok
  rw [countNever, countEvery n _ every, Nat.zero_add, Nat.one_mul] at r
  omega

/-- The selected half of the chain has n edges, and the right answer
    at offset i is the parity of the number n+i of positive words. -/
def edges (q : Nat) := 2 ^ (4 * q * q - 1)

theorem room (q : Nat) (big : 2 ≤ q) :
    (2^q + 1)^(q+1) < edges q := by
  have sq : 2 * q ≤ q * q := Nat.mul_le_mul_right q big
  have expo : (q + 1) * (q + 1) < 4 * q * q - 1 := by
    simp only [Nat.add_mul, Nat.mul_add, Nat.mul_one, Nat.one_mul, Nat.mul_assoc]
    omega
  have pos := Nat.two_pow_pos q
  have bound : 2^q + 1 ≤ 2^(q+1) := by rw [Nat.pow_succ]; omega
  unfold edges
  apply Nat.lt_of_le_of_lt (Nat.pow_le_pow_left bound (q+1))
  rw [← Nat.pow_mul]
  exact Nat.pow_lt_pow_of_lt (by decide) expo

theorem stage (q : Nat) (big : 12 ≤ q) (levels : List (List Signal))
    (height : levels.length ≤ q + 1)
    (width : ∀ bs ∈ levels, bs.length ≤ 2^q)
    (ok : admissible (edges q) never levels)
    (out : Nat → Option Nat)
    (same : ∀ i, i < edges q → ¬ total never levels i → out i = out (i+1)) :
    ∃ i, i ≤ edges q ∧ out i ≠ some ((edges q + i) % 2) := by
  have cap := Nat.le_trans (powerBound _ _ width)
    (Nat.pow_le_pow_right (Nat.succ_pos _) height)
  have fewer := Nat.lt_of_le_of_lt cap (room q (by omega))
  apply error _ levels ok out (fun i => some ((edges q + i) % 2)) same
  · intro i _
    simp only [ne_eq, Option.some.injEq]
    omega
  · omega

#print axioms room
#print axioms stage

#print axioms charge
#print axioms oneLevel
#print axioms runs
#print axioms powerBound
#print axioms error

end IntervalChain
