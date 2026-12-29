import Mathlib.Data.Nat.Find

/-! Unpadded graph on three blocks, with gate indices starting at zero. -/
namespace EndpointPath

abbrev Bits (g : Nat) := Fin g → Bool

@[ext] structure State (g : Nat) where
  c : Bits g
  d : Bits g
  z : Bits g

variable {g : Nat}

def before (c : Bits g) (i : Fin g) :=
  if h : 0 < i.val then c ⟨i.val-1, by omega⟩ else true

def after (c : Bits g) (i : Fin g) :=
  if h : i.val+1 < g then c ⟨i.val+1, h⟩ else false

def succMap (f : Fin g → Bits g → Bool) (x : State g) : State g where
  c := before x.c
  d := fun i => if x.c i then x.d i else before x.c i && f i x.d
  z := fun i => (x.c i && (!before x.c i || (x.d i != f i x.d))) && !x.z i

def predMap (x : State g) : State g where
  c := after x.c
  d := fun i => after x.c i && x.d i
  z := x.z

def word (a : Bits g) (t : Nat) : State g where
  c := fun i => decide (i.val < t)
  d := fun i => decide (i.val < t) && a i
  z := fun _ => false

-- Each gate takes its evaluated value when the earlier data are correct.
def prefixLaw (f : Fin g → Bits g → Bool) (a : Bits g) :=
  ∀ i d, (∀ j : Fin g, j.val < i.val → d j = a j) → f i d = a i

variable (f : Fin g → Bits g → Bool) (a : Bits g)

theorem beforeWord (i : Fin g) (t : Nat) :
    before (word a t).c i = decide (i.val < t+1) := by
  unfold before
  split
  · simp only [word, decide_eq_decide]
    omega
  · simp only [eq_comm (a := true), decide_eq_true_eq]
    omega

theorem afterWord (i : Fin g) (t : Nat) (lt : t < g) :
    after (word a (t+1)).c i = decide (i.val < t) := by
  unfold after
  split
  · simp [word]
  · simp only [eq_comm (a := false), decide_eq_false_iff_not]
    omega

theorem forward (law : prefixLaw f a) (t : Nat) :
    succMap f (word a t) = word a (t+1) := by
  have step : ∀ i : Fin g, i.val ≤ t → f i (word a t).d = a i := by
    intro i hi
    apply law
    intro j hj
    simp [word, show j.val < t by omega]
  apply State.ext
  · exact funext (fun i => beforeWord a i t)
  · funext i
    simp only [succMap, beforeWord]
    by_cases hi : i.val < t
    · simp [word, hi, show i.val < t+1 by omega]
    · by_cases now : i.val < t+1
      · rw [step i (by omega)]
        simp [word, hi, now]
      · simp [word, hi, now]
  · funext i
    simp only [succMap, beforeWord]
    by_cases hi : i.val < t
    · rw [step i (by omega)]
      simp [word, hi, show i.val < t+1 by omega]
    · simp [word, hi]

theorem backward (t : Nat) (lt : t < g) :
    predMap (word a (t+1)) = word a t := by
  apply State.ext
  · exact funext (fun i => afterWord a i t lt)
  · funext i
    simp only [predMap, afterWord a _ t lt]
    by_cases hi : i.val < t
    · simp [word, hi, show i.val < t+1 by omega]
    · simp [word, hi]
  · rfl

theorem initial : predMap (word a 0) = word a 0 := by
  apply State.ext
  · funext i
    simp only [predMap, after]
    split <;> simp [word]
  · funext i
    simp [predMap, word]
  · rfl

private theorem checkBit (c p d v z : Bool)
    (eq : ((c && (!p || (d != v))) && !z) = z) :
    z = false ∧ (c = true → p = true ∧ d = v) := by
  cases c <;> cases p <;> cases d <;> cases v <;> cases z <;> simp_all

theorem onlyWord (pos : 0 < g) (law : prefixLaw f a) (x : State g)
    (eq : predMap (succMap f x) = x) : ∃ t < g, x = word a t := by
  classical
  have cc := congrArg State.c eq
  have checks (i : Fin g) := checkBit (x.c i) (before x.c i) (x.d i) (f i x.d)
    (x.z i) (congrFun (congrArg State.z eq) i)
  have existsZero : ∃ t : Nat, ∃ i : Fin g, i.val = t ∧ x.c i = false := by
    let i : Fin g := ⟨g-1, by omega⟩
    refine ⟨i.val, i, rfl, ?_⟩
    rw [← cc]
    have hl : ¬ i.val+1 < g := by unfold i; simp; omega
    simp [predMap, after, hl]
  let t := Nat.find existsZero
  obtain ⟨first, hfirst, zero⟩ := Nat.find_spec existsZero
  have ft : first.val = t := hfirst
  have clocks : ∀ i, x.c i = decide (i.val < t) := by
    intro i
    induction hmi : i.val using Nat.strong_induction_on generalizing i with
    | h m ih =>
      by_cases low : m < t
      · have nz : x.c i ≠ false := fun e => Nat.find_min existsZero low ⟨i, hmi, e⟩
        rw [decide_eq_true low]
        cases e : x.c i with
        | true => rfl
        | false => exact (nz e).elim
      · rw [decide_eq_false (by omega)]
        by_cases start : i.val = t
        · rw [show i = first by exact Fin.ext (by omega)]
          exact zero
        · have hi : 0 < i.val := by omega
          let j : Fin g := ⟨i.val-1, by omega⟩
          have eqj := ih j.val (by unfold j; simp; omega) j rfl
          have prior : before x.c i = false := by
            rw [before, dif_pos hi]
            change x.c j = false
            rw [eqj, decide_eq_false (by unfold j; simp; omega)]
          cases e : x.c i with
          | false => rfl
          | true => exact False.elim (by simpa [prior] using ((checks i).2 e).1)
  refine ⟨t, by omega, State.ext (funext clocks) ?_ (funext fun i => (checks i).1)⟩
  funext i
  induction hmi : i.val using Nat.strong_induction_on generalizing i with
  | h m ih =>
    by_cases low : m < t
    · have bit : x.c i = true := by rw [clocks]; simp [hmi, low]
      have evaluated : f i x.d = a i := by
        apply law
        intro j hj
        have sub := ih j.val (by omega) j rfl
        simpa [word, show j.val < t by omega] using sub
      rw [((checks i).2 bit).2, evaluated]
      simp [word, hmi, low]
    · have out := congrFun (congrArg State.d eq) i
      change (after (succMap f x).c i && (succMap f x).d i) = x.d i at out
      have ci : after (succMap f x).c i = x.c i := congrFun cc i
      rw [ci, clocks] at out
      simpa [word, hmi, low] using out.symm

theorem edgeIff (pos : 0 < g) (law : prefixLaw f a) (x y : State g) :
    (succMap f x = y ∧ predMap y = x) ↔
      ∃ t < g, x = word a t ∧ y = word a (t+1) := by
  constructor
  · rintro ⟨rfl, eq⟩
    obtain ⟨t, ht, rfl⟩ := onlyWord f a pos law x eq
    exact ⟨t, ht, rfl, forward f a law t⟩
  · rintro ⟨t, ht, rfl, rfl⟩
    exact ⟨forward f a law t, backward a t ht⟩

#print axioms initial
#print axioms edgeIff

end EndpointPath
