import Mathlib.Data.List.Basic
import Mathlib.Data.List.Count
import Mathlib.Data.Nat.ModEq
import Mathlib.Data.Nat.GCD.Basic

namespace LiveReplay

/- A step consumes one fresh bit including all pauses up to the next
   request. The application only uses prefixes reaching that request.
   Histories in this specification witness the ordinal at a cell. -/
variable {C : Type} (step : C → Bool → C) (site : C → ℕ)
abbrev Key := ℕ × ℕ
abbrev History := List ℕ
abbrev Word := List Bool

def key (c : C) (h : History) : Key := (site c, h.count (site c) + 1)

/- The final event is stop. Every earlier event is a one. -/
def script (c : C) (h : History) : Word → List Key
  | [] => [key site c h]
  | b :: bs =>
    let later := script (step c b) (site c :: h) bs
    if b then key site c h :: later else later

theorem size (c : C) (h : History) (bs : Word) :
    (script step site c h bs).length = bs.count true + 1 := by
  induction bs generalizing c h with
  | nil => rfl
  | cons b bs ih => cases b <;> simp [script, ih, List.count_cons]

theorem fresh (c : C) (h : History) (bs : Word) (i n : ℕ)
    (hn : n ≤ h.count i) : (i,n) ∉ script step site c h bs := by
  have diff (z : C) (prev : History) (le : n ≤ prev.count i) :
      (i,n) ≠ key site z prev := by
    unfold key
    rintro he
    have same := (Prod.mk.inj he).1
    have ord := (Prod.mk.inj he).2
    rw [← same] at ord
    omega
  induction bs generalizing c h with
  | nil => simpa only [script, List.mem_singleton] using diff c h hn
  | cons b bs ih =>
    have h' : n ≤ (site c :: h).count i := by
      rw [List.count_cons]
      omega
    have tail := ih (step c b) (site c :: h) h'
    cases b <;> simp [script, diff c h hn, tail]

/- The natural number is a proof bound for the number of fresh events.
   The machine needs no such clock. -/
def execute (c : C) (h : History) (events : List Key) : ℕ → Option C
  | 0 => none
  | fuel + 1 =>
    match events with
    | [] => none
    | mark :: rest =>
      if key site c h = mark then
        if rest.isEmpty then some c
        else execute (step c true) (site c :: h) rest fuel
      else execute (step c false) (site c :: h) events fuel

theorem restored (c : C) (h : History) (bs : Word) :
    execute step site c h (script step site c h bs) (bs.length + 1) =
      some (bs.foldl step c) := by
  induction bs generalizing c h with
  | nil => simp [script, execute]
  | cons b bs ih =>
    have live : script step site (step c b) (site c :: h) bs ≠ [] := by
      intro e
      have hl := size step site (step c b) (site c :: h) bs
      rw [e, List.length_nil] at hl
      omega
    have late : key site c h ∉ script step site (step c b) (site c :: h) bs := by
      exact fresh step site _ _ _ _ _ (by simp [List.count_cons])
    cases b with
    | true =>
      simpa [script, execute, live] using ih (step c true) (site c :: h)
    | false =>
      have hstep := ih (step c false) (site c :: h)
      cases he : script step site (step c false) (site c :: h) bs with
      | nil => contradiction
      | cons mark rest =>
        rw [he, List.mem_cons, not_or] at late
        rw [he] at hstep
        simp only [script, Bool.false_eq_true, ↓reduceIte, List.length_cons, List.foldl_cons,
          he, execute, late.1]
        exact hstep

theorem join (c : C) (pre localBits suffix : Word) :
    (execute step site c [] (script step site c [] pre) (pre.length + 1)).map
      (fun z => suffix.foldl step (localBits.foldl step z)) =
      some ((pre ++ localBits ++ suffix).foldl step c) := by
  rw [restored]
  simp only [List.foldl_append]
  rfl

theorem four (c : C) (pre : Word) (few : pre.count true ≤ 3) :
    (script step site c [] pre).length ≤ 4 := by
  rw [size]
  omega

theorem align (D x y : ℕ) (hx : x < D) (hy : y < D) :
    ∃ i, i < D*(D+1) ∧ i%D = x ∧ i%(D+1) = y := by
  have co : Nat.Coprime D (D+1) := Nat.coprime_self_add_right.mpr (by simp)
  let i := Nat.chineseRemainder co x y
  refine ⟨i.val, Nat.chineseRemainder_lt_mul co x y (by omega) (by omega), ?_, ?_⟩
  · exact Eq.trans (show i.val % D = x % D from i.property.1) (Nat.mod_eq_of_lt hx)
  · exact Eq.trans (show i.val % (D+1) = y % (D+1) from i.property.2) (Nat.mod_eq_of_lt (by omega : y < D+1))

#print axioms size
#print axioms fresh
#print axioms restored
#print axioms join
#print axioms four
#print axioms align
end LiveReplay
