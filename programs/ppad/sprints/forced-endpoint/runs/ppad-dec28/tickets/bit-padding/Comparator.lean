import Std

/-! The auxiliary comparison in realization.md, using big-endian bit lists.
    Equations run from the low digit (the tail) up to the head. -/
namespace CrossingComparator

abbrev Word := List Bool

def value : Word → Nat
  | [] => 0
  | b :: bs => (if b then 2 ^ bs.length else 0) + value bs

def high (bits : Word) := bits.headD false

def step (x m prev : Bool) := if x = m then prev else m

def trace : Word → Word → Word
  | x :: xs, m :: ms =>
    let ys := trace xs ms
    step x m (high ys) :: ys
  | _, _ => []

-- Each simultaneous equation refers to the adjacent input trace bit.
def consistent : Word → Word → Word → Prop
  | [], [], [] => True
  | x :: xs, m :: ms, y :: ys =>
    y = step x m (high ys) ∧ consistent xs ms ys
  | _, _, _ => False

theorem fixedTrace {xs ms : Word} (h : xs.length = ms.length) (ys : Word) :
    consistent xs ms ys ↔ ys = trace xs ms := by
  induction xs generalizing ms ys with
  | nil =>
    cases ms <;> cases ys <;> simp_all [consistent, trace]
  | cons x xs ih =>
    cases ms with
    | nil => simp at h
    | cons m ms =>
      have ht : xs.length = ms.length := Nat.succ.inj h
      cases ys with
      | nil => simp [consistent, trace]
      | cons y ys =>
        simp only [consistent, ih ht, trace, List.cons.injEq]
        constructor <;> rintro ⟨hy, rfl⟩ <;> exact ⟨hy, rfl⟩

theorem width {xs ms : Word} (h : xs.length = ms.length) :
    (trace xs ms).length = xs.length := by
  induction xs generalizing ms with
  | nil => cases ms <;> rfl
  | cons x xs ih =>
    cases ms with
    | nil => simp at h
    | cons m ms => simp [trace, ih (Nat.succ.inj h)]

theorem fits (xs : Word) : value xs < 2 ^ xs.length := by
  induction xs with
  | nil => simp [value]
  | cons x xs ih =>
    cases x <;> simp [value, Nat.pow_succ] <;> omega

theorem correct {xs ms : Word} (h : xs.length = ms.length) :
    high (trace xs ms) = true ↔ value xs < value ms := by
  induction xs generalizing ms with
  | nil => cases ms <;> simp_all [trace, high, value]
  | cons x xs ih =>
    cases ms with
    | nil => simp at h
    | cons m ms =>
      have ht : xs.length = ms.length := Nat.succ.inj h
      have h1 := fits xs
      have h2 := fits ms
      rw [ht] at h1
      change step x m (high (trace xs ms)) = true ↔ _
      cases x <;> cases m <;> simp [step, value, ht, ih ht] <;> omega

def fixed (xs ms ys : Word) (w : Bool) :=
  consistent xs ms ys ∧ (if high ys then false else !w) = w

theorem active {xs ms : Word} (h : xs.length = ms.length) (ys : Word) (w : Bool) :
    fixed xs ms ys w ↔ ys = trace xs ms ∧ w = false ∧ value xs < value ms := by
  simp only [fixed, fixedTrace h]
  by_cases e : ys = trace xs ms
  · subst ys
    rw [← correct h]
    cases (high (trace xs ms)) <;> cases w <;> simp
  · simp [e]

theorem uniqueWord {xs zs : Word} (h : xs.length = zs.length)
    (e : value xs = value zs) : xs = zs := by
  induction xs generalizing zs with
  | nil => cases zs <;> simp_all
  | cons x xs ih =>
    cases zs with
    | nil => simp at h
    | cons z zs =>
      have ht : xs.length = zs.length := Nat.succ.inj h
      have h1 := fits xs
      have h2 := fits zs
      rw [ht] at h1
      cases x <;> cases z <;> simp [value, ht] at e
      · rw [ih ht e]
      · omega
      · omega
      · rw [ih ht e]

theorem encode (n a : Nat) (h : a < 2 ^ n) :
    ∃ xs : Word, xs.length = n ∧ value xs = a := by
  induction n generalizing a with
  | zero =>
    simp at h
    exact ⟨[], rfl, by simp [value, h]⟩
  | succ n ih =>
    rw [Nat.pow_succ] at h
    by_cases ha : a < 2 ^ n
    · obtain ⟨xs, hn, hx⟩ := ih a ha
      exact ⟨false :: xs, by simp [hn], by simp [value, hx]⟩
    · obtain ⟨xs, hn, hx⟩ := ih (a - 2 ^ n) (by omega)
      exact ⟨true :: xs, by simp [hn], by simp [value, hn, hx]; omega⟩

-- The numeric labels below the limit index the active assignments bijectively.
theorem indexing (ms : Word) (a : Nat) :
    a < value ms ↔ ∃ xs ys w, List.length xs = ms.length ∧ value xs = a ∧
      List.length ys = ms.length ∧ fixed xs ms ys w ∧
      (∀ zs us v, List.length zs = ms.length → value zs = a →
        fixed zs ms us v → zs = xs ∧ us = ys ∧ v = w) := by
  constructor
  · intro ha
    obtain ⟨xs, hn, hx⟩ := encode ms.length a (Nat.lt_trans ha (fits ms))
    refine ⟨xs, trace xs ms, false, hn, hx, (width hn).trans hn,
      (active hn _ _).mpr ⟨rfl, rfl, hx ▸ ha⟩, ?_⟩
    intro zs us v hz he hf
    have eq := uniqueWord (hz.trans hn.symm) (he.trans hx.symm)
    subst zs
    obtain ⟨hy, hw, _⟩ := (active hn _ _).mp hf
    exact ⟨rfl, hy, hw⟩
  · rintro ⟨xs, ys, w, hn, rfl, _, hf, _⟩
    exact ((active hn _ _).mp hf).2.2

#print axioms active
#print axioms indexing
end CrossingComparator
