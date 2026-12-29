import Mathlib.Data.Nat.Find

/-! Mutual edges of the clock of cube.md. Store clocks as naturals indexed
functions extended by zeros. Neither proposal reads past the last physical bit
and each writes only zeros past that bit. -/
namespace ThreeClock
abbrev Clock := ℕ → Bool

def pref (k : ℕ) : Clock := fun i => decide (i < k)

def tick (h : ℕ) (t : Clock) : Clock
  | 0 => true
  | j + 1 => if j < h+2 then t j && (decide (j = 0) || t (j-1)) else false

def prev (h : ℕ) (t : Clock) : Clock :=
  fun i => if i < h+2 then t (i+1) else false

theorem advance (h k : ℕ) (hk : k ≤ h+2) :
    tick h (pref k) = pref (k+1) := by
  funext j
  cases j with
  | zero => simp [tick, pref]
  | succ j =>
    by_cases a : j < k
    · have b : j < h+2 := by omega
      have d : j = 0 ∨ j-1 < k := by omega
      simp [tick, pref, b, a, d]
    · simp [tick, pref, a]

theorem retreat (h k : ℕ) (hk : k ≤ h+2) :
    prev h (pref (k+1)) = pref k := by
  funext i
  by_cases a : i < h+2
  · simp [prev, pref, a]
  · have b : ¬i < k := by omega
    simp [prev, pref, a, b]

theorem prefix_of_tail (h : ℕ) (t : Clock) (fix : prev h (tick h t) = t) :
    ∃ k ≤ h+2, t = pref k := by
  have endbit : t (h+2) = false := by
    have := congrFun fix (h+2)
    simpa [prev] using this.symm
  have ex : ∃ j, t j = false := ⟨_, endbit⟩
  let k := Nat.find ex
  have all : ∀ i, k ≤ i → t i = false := by
    intro i hi
    induction i, hi using Nat.le_induction with
    | base => exact Nat.find_spec ex
    | succ i _ ih =>
      have eq := congrFun fix (i+1)
      by_cases b : i+1 < h+2 <;> simpa [prev, tick, b, ih] using eq.symm
  refine ⟨k, Nat.find_min' ex endbit, ?_⟩
  funext i
  by_cases b : i < k
  · have ne : t i ≠ false := Nat.find_min ex b
    cases h : t i <;> simp_all [pref]
  · simp [pref, b, all i (by omega)]

variable {I : Type}
structure Layers (I : Type) where
  h : ℕ
  level : I → ℕ
  bound : ∀ i, level i ≤ h
  value : I → Bool
  update : (I → Bool) → I → Bool
  correct : ∀ z i, (∀ j, level j + 1 = level i → z j = value j) → update z i = value i
  empty : ∀ z i, 0 < level i → (∀ j, level j + 1 = level i → z j = false) → update z i = false

structure Word (I : Type) where
  clock : Clock
  data : I → Bool
  a : Bool
  b : Bool

namespace Layers
variable (l : Layers I)

def word (k : ℕ) : Word I :=
  ⟨pref k, fun i => decide (l.level i < k) && l.value i, false, false⟩

def f (x : Word I) : Word I :=
  ⟨tick l.h x.clock, l.update x.data, x.clock l.h && !x.clock (l.h+1), x.a && !x.b⟩

def g (x : Word I) : Word I :=
  ⟨prev l.h x.clock, fun i => x.clock (l.level i + 1) && x.data i, x.a, x.b⟩

theorem exact_data (k : ℕ) (z : I → Bool)
    (hz : ∀ i, z i = (pref k (l.level i) && l.update z i)) :
    z = (l.word k).data := by
  have value : ∀ d, ∀ i, l.level i = d → d < k → z i = l.value i := by
    intro d
    induction d with
    | zero =>
      intro i hi hk
      have same := l.correct z i (by intro j hj; omega)
      rw [hz i, same]
      simp [pref, hi, hk]
    | succ d ih =>
      intro i hi hk
      have same := l.correct z i (by
        intro j hj
        exact ih j (by omega) (by omega))
      rw [hz i, same]
      simp [pref, hi, hk]
  funext i
  by_cases a : l.level i < k
  · simp [word, a, value _ i rfl a]
  · rw [hz i]
    simp [pref, word, a]

theorem tail (x : Word I) (hx : l.g (l.f x) = x) :
    ∃ k ≤ l.h+2, k ≠ l.h+1 ∧ x = l.word k := by
  rcases x with ⟨t, z, a, b⟩
  simp only [g, f, Word.mk.injEq] at hx
  obtain ⟨clk, data, aa, bb⟩ := hx
  obtain ⟨k, hk, rfl⟩ := prefix_of_tail l.h t clk
  have clear : a = false ∧ b = false := by
    cases a <;> cases b <;> simp_all only [Bool.not_true, Bool.not_false,
      Bool.false_and, Bool.true_and, Bool.false_eq_true, Bool.true_eq_false, and_self]
  obtain ⟨rfl, rfl⟩ := clear
  have skip : k ≠ l.h+1 := by
    intro eq
    simp [pref, eq] at aa
  have ez := l.exact_data k z (fun i => by
    have bit := (congrFun data i).symm
    have ce := congrFun clk (l.level i)
    have hlt : l.level i < l.h+2 := by have := l.bound i; omega
    simp only [prev, if_pos hlt] at ce
    rw [ce] at bit
    exact bit)
  refine ⟨k, hk, skip, ?_⟩
  rw [ez]
  rfl

theorem move (k : ℕ) (hk : k ≤ l.h+2) (skip : k ≠ l.h+1) :
    l.f (l.word k) = l.word (k+1) ∧ l.g (l.word (k+1)) = l.word k := by
  have step : l.update (l.word k).data = (l.word (k+1)).data := by
    funext i
    by_cases a : l.level i < k+1
    · have ok := l.correct (l.word k).data i (by
        intro j hj
        have b : l.level j < k := by omega
        simp [word, b])
      rw [ok]
      simp [word, a]
    · have off := l.empty (l.word k).data i (by omega) (by
        intro j hj
        have b : ¬l.level j < k := by omega
        simp [word, b])
      rw [off]
      simp [word, a]
  have back : (fun i => pref (k+1) (l.level i + 1) && (l.word (k+1)).data i) =
      (l.word k).data := by
    funext i
    by_cases a : l.level i < k
    · have b : l.level i < k+1 := by omega
      simp [pref, word, a, b]
    · simp [pref, word, a]
  have mask : (pref k l.h && !pref k (l.h+1)) = false := by
    by_cases b : l.h < k
    · have b' : l.h+1 < k := by omega
      simp [pref, b']
    · simp [pref, b]
  constructor
  · change Word.mk (tick l.h (pref k)) (l.update (l.word k).data)
      (pref k l.h && !pref k (l.h+1)) false = _
    rw [advance _ _ hk, step, mask]
    rfl
  · change Word.mk (prev l.h (pref (k+1)))
      (fun i => pref (k+1) (l.level i + 1) && (l.word (k+1)).data i) false false = _
    rw [retreat _ _ hk, back]
    rfl

def edge (x y : Word I) := l.f x = y ∧ l.g y = x

theorem edges (x y : Word I) :
    l.edge x y ↔ ∃ k ≤ l.h+2, k ≠ l.h+1 ∧ x = l.word k ∧ y = l.word (k+1) := by
  constructor
  · rintro ⟨rfl, hx⟩
    obtain ⟨k, hk, hs, rfl⟩ := l.tail x hx
    exact ⟨k, hk, hs, rfl, (l.move k hk hs).1⟩
  · rintro ⟨k, hk, hs, rfl, rfl⟩
    exact l.move k hk hs

theorem unique (i j : ℕ) : l.word i = l.word j ↔ i = j := by
  constructor
  · intro hx
    have h := congrArg Word.clock hx
    have a := congrFun h i
    have b := congrFun h j
    simp [word, pref] at a b
    omega
  · exact fun e => congrArg _ e

def answer (x : Word I) : Prop :=
  x ≠ l.word 0 ∧ ((∃ y, l.edge x y) ≠ (∃ y, l.edge y x))

theorem answers (x : Word I) :
    l.answer x ↔ x = l.word (l.h+1) ∨ x = l.word (l.h+2) ∨ x = l.word (l.h+3) := by
  have out (k : ℕ) : (∃ y, l.edge (l.word k) y) ↔ k ≤ l.h+2 ∧ k ≠ l.h+1 := by
    constructor
    · rintro ⟨y, hy⟩
      obtain ⟨i, hi, he, eq, _⟩ := (l.edges _ _).mp hy
      rw [(l.unique k i).mp eq]
      exact ⟨hi, he⟩
    · rintro ⟨a,b⟩
      exact ⟨_, l.move k a b⟩
  have inc (k : ℕ) : (∃ y, l.edge y (l.word k)) ↔
      0 < k ∧ k ≤ l.h+3 ∧ k ≠ l.h+2 := by
    constructor
    · rintro ⟨y, hy⟩
      obtain ⟨i, hi, he, _, eq⟩ := (l.edges _ _).mp hy
      have := (l.unique _ _).mp eq
      omega
    · rintro ⟨a,b,c⟩
      cases k with
      | zero => omega
      | succ j => exact ⟨_, l.move j (by omega) (by omega)⟩
  by_cases h : ∃ k, x = l.word k
  · obtain ⟨k, rfl⟩ := h
    simp only [answer, ne_eq, out, inc, l.unique, eq_iff_iff]
    omega
  · have ho : ¬∃ y, l.edge x y := by
      rintro ⟨y, hy⟩
      obtain ⟨i, _, _, hx, _⟩ := (l.edges _ _).mp hy
      exact h ⟨i, hx⟩
    have hi : ¬∃ y, l.edge y x := by
      rintro ⟨y, hy⟩
      obtain ⟨i, _, _, _, hx⟩ := (l.edges _ _).mp hy
      exact h ⟨_, hx⟩
    have no : ∀ k, x ≠ l.word k := fun k hx => h ⟨k, hx⟩
    simp [answer, ho, hi, no]

theorem source : l.g (l.word 0) = l.word 0 ∧ l.f (l.word 0) ≠ l.word 0 ∧
    l.g (l.f (l.word 0)) = l.word 0 := by
  have step := l.move 0 (by omega) (by omega)
  rw [step.1]
  refine ⟨?_, fun eq => by have := (l.unique _ _).mp eq; omega, step.2⟩
  simp [g, word]
  funext j
  simp [prev, pref]

theorem colour (i : I) (top : l.level i = l.h) (x : Word I) (hx : l.answer x) :
    x.data i = l.value i := by
  rcases (l.answers x).mp hx with h | h | h <;> simp [h, word, top]

#print axioms edges
#print axioms answers
#print axioms source
#print axioms colour
end Layers
end ThreeClock
