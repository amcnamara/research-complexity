import Std

/- Independent checks of the two length fields and physical timer heads.
   The product with the validation routine and the square image are not axioms
   of this file. They are discussed in the accompanying hand check. -/
namespace LayoutCheck

abbrev Word := List Bool
def unary (i : Nat) : Word := List.replicate i true ++ [false]
def frame (x : Word) := unary x.length ++ x
def code (e w : Word) (a : Nat) := frame e ++ frame w ++ List.replicate a true

theorem unary_split {i k : Nat} {s t : Word}
    (h : unary i ++ s = unary k ++ t) : i = k ∧ s = t := by
  induction i generalizing k with
  | zero => cases k <;> simp [unary, List.replicate_succ] at h ⊢; exact h
  | succ i ih =>
    cases k with
    | zero => simp [unary, List.replicate_succ] at h
    | succ k =>
      have same : unary i ++ s = unary k ++ t := by
        simpa [unary, List.replicate_succ] using h
      obtain ⟨a, b⟩ := ih same
      exact ⟨congrArg Nat.succ a, b⟩

theorem frame_split {x y s t : Word}
    (h : frame x ++ s = frame y ++ t) : x = y ∧ s = t := by
  simp only [frame, List.append_assoc] at h
  obtain ⟨len, eq⟩ := unary_split h
  have same := congrArg (List.take x.length) eq
  have left : List.take x.length (x ++ s) = x := by simp
  have right : List.take x.length (y ++ t) = y := by rw [len]; simp
  rw [left, right] at same
  subst y
  exact ⟨rfl, List.append_cancel_left eq⟩

theorem unique {e w f z : Word} {a b : Nat}
    (h : code e w a = code f z b) : e = f ∧ w = z ∧ a = b := by
  simp only [code, List.append_assoc] at h
  obtain ⟨he, tail⟩ := frame_split h
  obtain ⟨hw, last⟩ := frame_split tail
  exact ⟨he, hw, by simpa using congrArg List.length last⟩

theorem suffix_zero (e w f z s : Word) (a b : Nat) :
    code e w a ++ (false :: s) ≠ code f z b := by
  intro h
  simp only [code, List.append_assoc] at h
  have last := (frame_split (frame_split h).2).2
  have bad : false ∈ List.replicate b true := by rw [← last]; simp
  simp at bad

structure Head where
  pos : Nat
  right : Bool
  deriving DecidableEq

/-- Delimiters are at 0 and j+1. Only a destination causes reversal. -/
def tip (j : Nat) (h : Head) : Bool :=
  if h.right then decide (h.pos = j+1) else decide (h.pos = 0)

def advance (j : Nat) (h : Head) : Head :=
  if tip j h then ⟨h.pos, !h.right⟩
  else if h.right then ⟨h.pos+1, true⟩ else ⟨h.pos-1, false⟩

def age (j : Nat) (h : Head) := if h.right then h.pos else j+1-h.pos

theorem one (j : Nat) (h : Head) (v : h.pos ≤ j+1) :
    (advance j h).pos ≤ j+1 ∧
    (h.right = false → tip j h = false → 0 < h.pos) ∧
    age j h ≤ j+1 ∧
    (tip j h = true → age j h = j+1 ∧ age j (advance j h) = 0) ∧
    (tip j h = false → age j (advance j h) = age j h+1) := by
  rcases h with ⟨x, r⟩
  change x ≤ j+1 at v
  cases r
  · by_cases zero : x = 0 <;> simp [advance, tip, age, zero] <;> omega
  · by_cases endp : x = j+1 <;> simp [advance, tip, age, endp] <;> omega

/-- Carry is a function of the old tuple. The list recursion specifies
    one simultaneous transition and has no time cost in the timer model. -/
def tick (j : Nat) : List Head → List Head × Bool
  | [] => ([], true)
  | h :: hs =>
    if tip j h then (advance j h :: (tick j hs).1, (tick j hs).2)
    else (advance j h :: hs, false)

def valid (j : Nat) (hs : List Head) := ∀ h ∈ hs, h.pos ≤ j+1

def value (j : Nat) : List Head → Nat
  | [] => 0
  | h :: hs => age j h + (j+2) * value j hs

theorem valid_cons (j : Nat) (h : Head) (hs : List Head) :
    valid j (h :: hs) ↔ h.pos ≤ j+1 ∧ valid j hs := by
  simp [valid]

theorem bounded (j : Nat) (hs : List Head) (ok : valid j hs) :
    value j hs < (j+2)^hs.length := by
  induction hs with
  | nil => simp [value]
  | cons h hs ih =>
    obtain ⟨v, vs⟩ := (valid_cons j h hs).mp ok
    have small := (one j h v).2.2.1
    have carry := Nat.mul_le_mul_left (j+2) (Nat.succ_le_of_lt (ih vs))
    rw [Nat.mul_succ] at carry
    rw [value, List.length_cons, Nat.pow_succ']
    omega

theorem step (j : Nat) (hs : List Head) (ok : valid j hs) :
    valid j (tick j hs).1 ∧ (tick j hs).1.length = hs.length ∧
    ((tick j hs).2 = true → value j hs + 1 = (j+2)^hs.length) ∧
    ((tick j hs).2 = false → value j (tick j hs).1 = value j hs + 1) := by
  induction hs with
  | nil => simp [tick, valid, value]
  | cons h hs ih =>
    obtain ⟨v, vs⟩ := (valid_cons j h hs).mp ok
    obtain ⟨safe, _, _, reset, go⟩ := one j h v
    obtain ⟨rest, len, final, more⟩ := ih vs
    cases t : tip j h with
    | false =>
      simp only [tick, t, Bool.false_eq_true, if_false]
      refine ⟨(valid_cons _ _ _).mpr ⟨safe, vs⟩, rfl, by simp, ?_⟩
      intro _
      rw [value, value, go t]
      omega
    | true =>
      simp only [tick, t, if_true]
      refine ⟨(valid_cons _ _ _).mpr ⟨safe, rest⟩, by simp [len], ?_, ?_⟩
      · intro out
        rw [value, (reset t).1, List.length_cons, Nat.pow_succ', ← final out,
            Nat.mul_succ]
        omega
      · intro no
        rw [value, value, (reset t).1, (reset t).2, more no, Nat.mul_succ]
        omega

def start (d : Nat) := List.replicate d (Head.mk 0 true)

def after (j d : Nat) : Nat → List Head
  | 0 => start d
  | k+1 => (tick j (after j d k)).1

theorem before (j d k : Nat) (lt : k < (j+2)^d) :
    valid j (after j d k) ∧ (after j d k).length = d ∧ value j (after j d k) = k := by
  induction k with
  | zero =>
    have empty : value j (start d) = 0 := by
      clear lt
      induction d with
      | zero => rfl
      | succ d ih =>
        unfold start at *
        simp [List.replicate_succ, value, age, ih]
    refine ⟨?_, by simp [after, start], empty⟩
    intro h mem
    have eq := (List.mem_replicate.mp mem).2
    rw [eq]
    simp
  | succ k ih =>
    obtain ⟨valid0, len, val⟩ := ih (by omega)
    obtain ⟨ok, len1, out, more⟩ := step _ _ valid0
    refine ⟨ok, len1.trans len, ?_⟩
    cases he : (tick j (after j d k)).2 with
    | false => rw [after, more he, val]
    | true =>
      have eq := out he
      rw [len, val] at eq
      omega

/-- k counts completed test ticks. Only the tick that ends the full period
    emits a final relay. -/
theorem gate (j d k : Nat) (lt : k < (j+2)^d) :
    (tick j (after j d k)).2 = true ↔ k+1 = (j+2)^d := by
  obtain ⟨valid0, len, val⟩ := before j d k lt
  obtain ⟨ok, len1, out, more⟩ := step _ _ valid0
  constructor
  · intro h
    simpa [len, val] using out h
  · intro h
    cases he : (tick j (after j d k)).2 with
    | true => rfl
    | false =>
      have bound := bounded _ _ ok
      rw [len1, len, more he, val] at bound
      omega

/-- A result held after r test steps is available before the terminal
    transition. The setup charges the two delimiters and start separately. -/
theorem charged (j d r k : Nat) (early : r < (j+2)^d) (lt : k < (j+2)^d)
    (pulse : (tick j (after j d k)).2 = true) :
    r ≤ k ∧ 1+j+1+j+1+(k+1) = 2*j+3+(j+2)^d := by
  have last := (gate j d k lt).mp pulse
  omega

theorem exists_final (j d : Nat) :
    ∃ k < (j+2)^d, (tick j (after j d k)).2 = true := by
  have pos : 0 < (j+2)^d := Nat.pow_pos (by omega)
  have lt : (j+2)^d-1 < (j+2)^d := by omega
  exact ⟨_, lt, (gate _ _ _ lt).mpr (by omega)⟩

#print axioms charged
#print axioms exists_final
#print axioms unary_split
#print axioms frame_split
#print axioms unique
#print axioms suffix_zero
#print axioms one
#print axioms bounded
#print axioms step
#print axioms before
#print axioms gate

end LayoutCheck
