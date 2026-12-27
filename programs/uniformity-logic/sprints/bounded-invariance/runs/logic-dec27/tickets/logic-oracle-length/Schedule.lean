import Std.Tactic

/-!
Delayed recognition of a wrong answer. An input i is covered by the
program tested for it, even if the defect is certified much later.
-/
namespace Schedule
abbrev Test := Nat → Nat → Nat → Bool

def advance (T : Test) (j : Nat) (f : Nat → Nat) :=
  (List.range (j+1)).any (fun i => f i == f j && T (f j) i j)

def table (T : Test) : Nat → Nat → Nat
  | 0 => fun _ => 1
  | j+1 =>
    let f := table T j
    fun k => if k ≤ j then f k else if advance T j f then f j + 1 else f j

def g (T : Test) (k : Nat) := table T k k

variable {T : Test} {B : Nat → Nat → Prop}

theorem retain (T : Test) (j i : Nat) (h : i ≤ j) : table T j i = g T i := by
  induction j with
  | zero =>
    obtain rfl : i = 0 := by omega
    rfl
  | succ j ih =>
    by_cases he : i = j+1
    · subst i; rfl
    · simp only [table, if_pos (show i ≤ j by omega)]
      exact ih (by omega)

theorem step (T : Test) (j : Nat) :
    g T (j+1) = if advance T j (table T j) then g T j + 1 else g T j := by
  simp only [g, table, if_neg (Nat.not_succ_le_self _)]

theorem certificate (T : Test) (j : Nat) :
    advance T j (table T j) = true ↔
    ∃ i, i ≤ j ∧ g T i = g T j ∧ T (g T j) i j = true := by
  simp only [advance, List.any_eq_true, List.mem_range, Bool.and_eq_true, beq_iff_eq]
  constructor
  · rintro ⟨i,hi,e,b⟩
    rw [retain T j i (by omega)] at e
    exact ⟨i,by omega,e,b⟩
  · rintro ⟨i,hi,e,b⟩
    rw [← retain T j i hi] at e
    exact ⟨i,by omega,e,b⟩

theorem size (T : Test) (i : Nat) : 1 ≤ g T i ∧ g T i ≤ i+1 := by
  induction i with
  | zero => exact ⟨Nat.le_refl _,Nat.le_refl _⟩
  | succ i ih => rw [step]; split <;> omega

theorem mono (T : Test) (i j : Nat) (le : i ≤ j) : g T i ≤ g T j := by
  obtain ⟨d,rfl⟩ := Nat.exists_eq_add_of_le le
  induction d with
  | zero => exact Nat.le_refl _
  | succ d ih => rw [← Nat.add_assoc,step]; split <;> omega

structure Valid (T : Test) (B : Nat → Nat → Prop) : Prop where
  sound : ∀ e i j, T e i j = true → B e i
  eventual : ∀ e i, B e i → ∃ m, ∀ j, m ≤ j → T e i j = true
  late : ∀ e, 0 < e → ∀ n, ∃ i, n ≤ i ∧ B e i

theorem progress (h : Valid T B) (n : Nat) :
    ∃ j, n ≤ j ∧ g T j = g T n ∧ advance T j (table T j) = true := by
  apply Classical.byContradiction
  intro bad
  have stays : ∀ j, n ≤ j → g T j = g T n := by
    intro j hj
    obtain ⟨d,rfl⟩ := Nat.exists_eq_add_of_le hj
    induction d with
    | zero => rfl
    | succ d ih =>
      have eq := ih (by omega)
      have never : advance T (n+d) (table T (n+d)) ≠ true :=
        fun ht => bad ⟨n+d,by omega,eq,ht⟩
      rw [← Nat.add_assoc,step,if_neg never,eq]
  obtain ⟨i,hi,bi⟩ := h.late _ (size T n).1 n
  obtain ⟨m,hm⟩ := h.eventual _ _ bi
  let j := max i m
  have a : i ≤ j := Nat.le_max_left _ _
  have b : n ≤ j := Nat.le_trans hi a
  refine bad ⟨j,b,stays j b,(certificate T j).mpr ⟨i,a,?_,?_⟩⟩
  · rw [stays i hi,stays j b]
  · rw [stays j b]; exact hm j (Nat.le_max_right _ _)

theorem reach (h : Valid T B) (e : Nat) (pos : 0 < e) : ∃ n, g T n = e := by
  obtain ⟨d,rfl⟩ := Nat.exists_eq_add_of_le pos
  induction d with
  | zero => exact ⟨0,rfl⟩
  | succ d ih =>
    obtain ⟨n,hg⟩ := ih (by omega)
    obtain ⟨j,_,eq,a⟩ := progress h n
    exact ⟨j+1,by rw [step,if_pos a,eq,hg,Nat.add_assoc]⟩

theorem defeats (h : Valid T B) (e : Nat) (pos : 0 < e) :
    ∃ i, g T i = e ∧ B e i := by
  obtain ⟨n,hg⟩ := reach h e pos
  obtain ⟨j,_,eq,a⟩ := progress h n
  obtain ⟨i,_,same,yes⟩ := (certificate T j).mp a
  rw [eq,hg] at yes same
  exact ⟨i,same,h.sound _ _ _ yes⟩

def width (e i : Nat) := (i/e + e) / e

theorem block (h e t : Nat) (p : 0 < e) (lt : t < e) :
    (e*h+t)/e = h ∧ (e*h+t)%e = t ∧
    h+1 ≤ e * width e (e*h+t) ∧ e * width e (e*h+t) ≤ h+e := by
  have d : (e*h+t)/e = h := by rw [Nat.mul_add_div p,Nat.div_eq_of_lt lt,Nat.add_zero]
  have m : (e*h+t)%e = t := by
    rw [Nat.add_comm,Nat.add_mul_mod_self_left,Nat.mod_eq_of_lt lt]
  refine ⟨d,m,?_⟩
  rw [width,d]
  have := Nat.div_add_mod (h+e) e
  have := Nat.mod_lt (h+e) p
  omega

theorem widthBound (e i : Nat) (pos : 0 < e) : 1 ≤ width e i ∧ width e i ≤ i+1 := by
  have l := Nat.div_add_mod (i/e+e) e
  have b := Nat.div_le_self i e
  have c := Nat.le_mul_of_pos_left i pos
  rw [width]
  constructor
  · apply (Nat.le_div_iff_mul_le pos).mpr
    rw [Nat.one_mul]; exact Nat.le_add_left _ _
  · apply Nat.le_of_mul_le_mul_left _ pos
    rw [Nat.mul_succ]
    omega

theorem sublinear (h : Valid T B) (C : Nat) :
    ∃ n, ∀ i, n ≤ i → C * width (g T i) i < i+1 := by
  obtain ⟨t,ht⟩ := reach h (2*C+1) (by omega)
  refine ⟨t+2*C,?_⟩
  intro i hi
  let e := g T i
  have p : 0 < e := (size T i).1
  have a := mono T t i (by omega)
  have b : 2*C ≤ e := by unfold e; omega
  have w := (widthBound e i p).1
  have bd := Nat.mul_div_le (i/e + e) e
  change e * width e i ≤ i/e + e at bd
  have l := Nat.mul_le_mul_right (width e i - 1) b
  rw [Nat.mul_assoc, Nat.mul_sub e, Nat.mul_one, Nat.mul_sub C, Nat.mul_one] at l
  have z := Nat.div_le_self i e
  change C * width e i < i+1
  omega

def clock (T : Test) (i : Nat) := (i+1)*g T i

theorem scale (h : Valid T B) (C : Nat) :
    ∃ n, ∀ i, n ≤ i → C*(i+1) < clock T i ∧ clock T i ≤ (i+1)^2 := by
  obtain ⟨n,hn⟩ := reach h (C+1) (by omega)
  refine ⟨n,?_⟩
  intro i hi
  rw [clock,Nat.mul_comm C,Nat.pow_two]
  have := mono T n i hi
  exact ⟨Nat.mul_lt_mul_of_pos_left (by omega) (by omega),
    Nat.mul_le_mul_left _ (size T i).2⟩

#print axioms defeats
#print axioms block
#print axioms sublinear
#print axioms scale
end Schedule
