/- Abstract wire traces for the two folds of the historical construction.
   The tails after an equal pair are unconstrained, even on repeated uses.
   All offsets are measured in units of the original low bit. -/
namespace Midpoint

abbrev Trace := List (Bool × Bool)

def fold (tie : Bool) : Trace → Bool
  | [] => tie
  | (c,b) :: t => (c && b) || ((c || b) && fold tie t)

-- Read x against a lower boundary y. A strict comparison allows y to
-- exceed the entire search interval. The weak comparison needs y inside.
def path (x y : Nat) : Nat → Trace → Prop
  | _, [] => True
  | l, (c,b) :: t =>
    let m := l + 2 ^ t.length
    (c = true ↔ m ≤ x) ∧ (b = true ↔ y < m) ∧
      (c ≠ b → path x y (if c then m else l) t)

theorem order (x y l : Nat) (t : Trace) (tie : Bool) (h : path x y l t)
    (hx : l ≤ x) (hy : l ≤ y) (ux : x < l + 2 ^ t.length)
    (uy : tie = true → y < l + 2 ^ t.length) :
    fold tie t = true ↔ y < x ∨ (x = y ∧ tie = true) := by
  induction t generalizing l with
  | nil =>
    simp only [List.length_nil, Nat.pow_zero, fold] at *
    cases tie <;> simp_all <;> omega
  | cons z t ih =>
    obtain ⟨c,b⟩ := z
    obtain ⟨hc,hb,ht⟩ := h
    rw [List.length_cons, Nat.pow_succ] at ux uy
    by_cases e : c = b
    · subst b
      cases c <;> simp [fold] at hc hb ⊢ <;> omega
    · have tail := ht e
      cases c <;> cases b <;> simp [fold] at e hc hb tail ⊢
      · apply ih _ tail <;> intros <;> omega
      · exact ih _ tail hc hb (by omega) (fun e => by have := uy e; omega)

def word : Trace → Nat
  | [] => 0
  | (c,_) :: t => (if c then 2 ^ t.length else 0) + word t

theorem replay (x l : Nat) (t : Trace) (h : path x x l t)
    (hx : l ≤ x) (ux : x < l + 2 ^ t.length) :
    l + word t = x ∧ ∀ z ∈ t, z.2 = !z.1 := by
  induction t generalizing l with
  | nil => simp at ux; simp [word]; omega
  | cons z t ih =>
    obtain ⟨c,b⟩ := z
    obtain ⟨hc,hb,ht⟩ := h
    rw [List.length_cons, Nat.pow_succ] at ux
    have op : b = !c := by cases b <;> cases c <;> simp at hc hb ⊢ <;> omega
    subst b
    have step := ht (by cases c <;> decide)
    obtain ⟨val,correct⟩ := ih _ step (by split <;> simp_all <;> omega)
      (by split <;> simp_all <;> omega)
    refine ⟨?_, ?_⟩
    · cases c <;> simp [word] at val ⊢ <;> omega
    · intro z hz
      rcases List.mem_cons.mp hz with rfl | hmem
      · rfl
      · exact correct _ hmem

-- Left offset l accumulates producer bits. Right offset r accumulates
-- supplied bits. The second predicate is the actual shifted inner query.
def shifted (n p q a : Nat) : Nat → Nat → Trace → Prop
  | _, _, [] => True
  | l, r, (c,b) :: t =>
    let d := 2 ^ t.length
    (c = true ↔ l + d ≤ p) ∧ (b = true ↔ a + (r + d) ≤ n + q) ∧
      (c ≠ b → shifted n p q a (if c then l+d else l) (if b then r+d else r) t)

theorem translate (n p q y l r : Nat) (t : Trace)
    (h : shifted n p q (y+q+1) l r t) (bal : l+r+2^t.length = n) :
    path p y l t := by
  induction t generalizing l r with
  | nil => trivial
  | cons z t ih =>
    obtain ⟨c,b⟩ := z
    obtain ⟨hc,hb,ht⟩ := h
    rw [List.length_cons, Nat.pow_succ] at bal
    refine ⟨hc, hb.trans (by omega), fun ne => ih _ _ (ht ne) ?_⟩
    cases c <;> cases b <;> simp at ne ⊢ <;> omega

theorem query (p q a : Nat) (t : Trace) (hp : p < 2 ^ t.length)
    (h : shifted (2 ^ t.length) p q a 0 0 t) :
    a ≤ q ∨ fold false t = true ↔ a ≤ p+q := by
  by_cases guard : a ≤ q
  · omega
  obtain ⟨y, rfl⟩ : ∃ y, a = y+q+1 := ⟨a-q-1, by omega⟩
  have ht := translate _ _ _ _ _ _ _ h (by simp)
  have he := order _ _ _ _ false ht (by omega) (by omega) (by simpa) (by simp)
  simp at he
  rw [he]
  omega

theorem finalPass (p q : Nat) (t : Trace) (hp : p < 2 ^ t.length)
    (h : shifted (2 ^ t.length) p q (p+q+1) 0 0 t) :
    word t = p ∧ ∀ z ∈ t, z.2 = !z.1 := by
  simpa using replay p 0 t (translate _ _ _ _ _ _ _ h (by simp)) (by omega) (by simpa)

-- Numeric semantics of the prefix of answers. The live circuit takes
-- each answer and its NOT as wires in the next threshold.
def build (ask : Nat → Bool) : Nat → Nat → Nat
  | 0, l => l
  | d+1, l =>
    let m := l + 2^d
    build ask d (if ask m then m else l)

theorem extract (ask : Nat → Bool) (s d l : Nat)
    (hl : l ≤ s) (hu : s < l + 2^d)
    (ok : ∀ m, l ≤ m → m < l + 2^d → (ask m = true ↔ m ≤ s)) :
    build ask d l = s := by
  induction d generalizing l with
  | zero => simp [build]; omega
  | succ d ih =>
    rw [Nat.pow_succ] at hu ok
    have pos : 0 < 2^d := Nat.pow_pos (by decide)
    have hm := ok (l + 2^d) (by omega) (by omega)
    simp only [build]
    split
    · apply ih (l + 2^d) (hm.mp (by assumption)) (by omega)
      intro m _ _
      exact ok m (by omega) (by omega)
    · have : ¬ l + 2^d ≤ s := mt hm.mpr (by assumption)
      apply ih l hl (by omega)
      intro m _ _
      exact ok m (by omega) (by omega)

-- Polynomial inequality for the separately audited counts of auxiliary gates.
def overhead (k : Nat) :=
  (22*k*(k+2) + 4*(k+1)*(k+2) + 4*k + 1)*(k+2) + 44*(k+2) + (k+1)

theorem charge (k : Nat) : overhead k ≤ 100*(k+2)^3 := by
  simp only [overhead, Nat.pow_succ, Nat.pow_zero, Nat.one_mul, Nat.add_mul,
    Nat.mul_add, Nat.mul_one, Nat.mul_assoc]
  omega

#print axioms order
#print axioms query
#print axioms finalPass
#print axioms extract
#print axioms charge
end Midpoint
