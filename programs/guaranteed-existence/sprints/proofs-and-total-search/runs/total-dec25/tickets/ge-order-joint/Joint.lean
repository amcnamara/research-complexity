import Mathlib.Data.List.Basic
import Mathlib.Data.List.FinRange
import Mathlib.Tactic.Ring

namespace Joint

variable {V : Type} {s : V → Bool}
abbrev Cube (V : Type) := List (V × V)

/-- A recorded comparison always runs from the winning side to the losing side. -/
def Cross (s : V → Bool) (c : Cube V) :=
  ∀ e ∈ c, s e.1 ≠ s e.2

def Source (s : V → Bool) (c : Cube V) (z : V) :=
  ∀ v, s z ≠ s v → (z, v) ∈ c

def Rectangle (c : Cube V) :=
  ∃ z w u v, z ≠ u ∧ w ≠ v ∧
    (z, w) ∈ c ∧ (w, u) ∈ c ∧ (u, v) ∈ c ∧ (v, z) ∈ c

def Legal (s : V → Bool) (c : Cube V) :=
  Cross s c ∧ ((∃ z, Source s c z) ∨ Rectangle c)

def Matrix (s : V → Bool) (f : V → V → Bool) :=
  ∀ x y, s x ≠ s y → f y x = !(f x y)

def value (f : V → V → Bool) : Cube V → ℕ
  | [] => 1
  | (x,y) :: c => if f x y then value f c else 0

def total (f : V → V → Bool) : List (Cube V) → ℕ
  | [] => 0
  | c :: cs => value f c + total f cs

theorem total_append (f : V → V → Bool) (A B : List (Cube V)) :
    total f (A ++ B) = total f A + total f B := by
  induction A with
  | nil => simp [total]
  | cons c A ih => simp [total, ih, Nat.add_assoc]

/-- The list is fixed outside the universal quantifier over matrices.
    Repeated literals are charged at every occurrence. -/
def Expands (s : V → Bool) (c : Cube V) (d : ℕ) :=
  ∃ L : List (Cube V), L.length ≤ 2^d ∧
    (∀ p ∈ L, Legal s p ∧ p.length ≤ c.length + d) ∧
    ∀ f, Matrix s f → total f L = value f c

variable {c : Cube V} {z v : V} {d : ℕ}

theorem leaf (h : Legal s c) : Expands s c d := by
  refine ⟨[c], ?_, ?_, ?_⟩
  · exact Nat.one_le_pow _ _ (by decide)
  · simp [h]
  · simp [total]

theorem cross_add (hc : Cross s c) (h : s z ≠ s v) :
    Cross s ((z,v)::c) := by
  intro e he
  rcases List.mem_cons.mp he with rfl | he
  · exact h
  · exact hc e he

theorem split (h : s z ≠ s v)
    (a : Expands s ((z,v)::c) d) (b : Expands s ((v,z)::c) d) :
    Expands s c (d+1) := by
  obtain ⟨A, ha, la, va⟩ := a
  obtain ⟨B, hb, lb, vb⟩ := b
  refine ⟨A ++ B, ?_, ?_, ?_⟩
  · rw [List.length_append, pow_succ]
    omega
  · intro p hp
    rcases List.mem_append.mp hp with hp | hp
    · obtain ⟨hl, hd⟩ := la p hp
      simp only [List.length_cons] at hd
      exact ⟨hl, by omega⟩
    · obtain ⟨hl, hd⟩ := lb p hp
      simp only [List.length_cons] at hd
      exact ⟨hl, by omega⟩
  · intro f hf
    rw [total_append, va f hf, vb f hf, value, value, hf z v h]
    cases f z v <;> simp

/-- Directed paths of recorded edges, allowing the empty path. -/
inductive Reach (c : Cube V) (z : V) : V → Prop
  | root : Reach c z z
  | step {u v : V} : Reach c z u → (u,v) ∈ c → Reach c z v

theorem Reach.lift {u x y : V} (h : Reach c u v)
    (hu : Reach ((x,y)::c) z u) : Reach ((x,y)::c) z v := by
  induction h with
  | root => exact hu
  | step _ he ih => exact .step ih (List.mem_cons_of_mem _ he)

theorem Reach.first {u : V} (h : Reach c z u) (hu : z ≠ u) :
    ∃ w, (z,w) ∈ c := by
  induction h with
  | root => exact False.elim (hu rfl)
  | @step u v _ he ih =>
    by_cases e : z = u
    · exact ⟨v, e.symm ▸ he⟩
    · exact ih e

/-- If all three-step walks from the root have their shortcut recorded,
    every reachable vertex is at distance at most two. -/
theorem shortWalk (h : Reach c z v)
    (shortcut : ∀ w u t, (z,w) ∈ c → (w,u) ∈ c → (u,t) ∈ c → (z,t) ∈ c) :
    z = v ∨ (z,v) ∈ c ∨ ∃ w, (z,w) ∈ c ∧ (w,v) ∈ c := by
  induction h with
  | root => exact Or.inl rfl
  | @step u v _ he ih =>
    rcases ih with rfl | hz | ⟨w, hw, hu⟩
    · exact Or.inr (Or.inl he)
    · exact Or.inr (Or.inr ⟨u, hz, he⟩)
    · exact Or.inr (Or.inl (shortcut w u v hw hu he))

theorem triple {a b c' d' : Bool} (ab : a ≠ b) (bc : b ≠ c') (cd : c' ≠ d') :
    a ≠ d' := by
  cases a <;> cases b <;> cases c' <;> cases d' <;> simp_all

/-- It suffices to select a missing shortcut anywhere in the recorded tree. -/
theorem missing (hc : Cross s c) (hr : ∀ t, s z ≠ s t → Reach c z t)
    (hs : ¬ Source s c z) :
    ∃ w u t, (z,w) ∈ c ∧ (w,u) ∈ c ∧ (u,t) ∈ c ∧ (z,t) ∉ c := by
  by_contra h
  apply hs
  intro t opp
  have shortcut : ∀ w u t, (z,w) ∈ c → (w,u) ∈ c → (u,t) ∈ c → (z,t) ∈ c := by
    intro w u q hw hu hq
    by_contra e
    exact h ⟨w, u, q, hw, hu, hq, e⟩
  rcases shortWalk (hr t opp) shortcut with rfl | ht | ⟨w, hw, ht⟩
  · exact False.elim (opp rfl)
  · exact ht
  · exact False.elim (triple (hc _ hw) (hc _ ht) opp.symm rfl)

/-- Each step either certifies a rectangle immediately or removes one
    opponent from the list still needing a direct win. -/
theorem completeStar (d : ℕ) (xs : List V) (hd : xs.length ≤ d)
    (hc : Cross s c) (hr : ∀ t, s z ≠ s t → Reach c z t)
    (hx : ∀ t, s z ≠ s t → (z,t) ∈ c ∨ t ∈ xs) : Expands s c d := by
  classical
  induction d generalizing c xs with
  | zero =>
    have e : xs = [] := List.eq_nil_of_length_eq_zero (by omega)
    exact leaf ⟨hc, Or.inl ⟨z, fun t h => (hx t h).resolve_right (by simp [e])⟩⟩
  | succ d ih =>
    by_cases win : Source s c z
    · exact leaf ⟨hc, Or.inl ⟨z, win⟩⟩
    obtain ⟨w, u, t, hw, hu, ht, no⟩ := missing hc hr win
    have opp : s z ≠ s t := triple (hc _ hw) (hc _ hu) (hc _ ht)
    have mem := (hx t opp).resolve_left no
    apply split opp
    · apply ih (xs.erase t) (by rw [List.length_erase_of_mem mem]; omega)
        (cross_add hc opp) (fun q h => (hr q h).lift .root)
      intro q h
      by_cases eq : q = t
      · exact Or.inl (by simp [eq])
      rcases hx q h with hq | hq
      · exact Or.inl (List.mem_cons_of_mem _ hq)
      · exact Or.inr ((List.mem_erase_of_ne eq).mpr hq)
    · have zu : z ≠ u := fun e => no (e.symm ▸ ht)
      have wt : w ≠ t := fun e => no (e ▸ hw)
      exact leaf ⟨cross_add hc opp.symm, Or.inr
        ⟨z, w, u, t, zu, wt, List.mem_cons_of_mem _ hw, List.mem_cons_of_mem _ hu,
          List.mem_cons_of_mem _ ht, List.mem_cons_self⟩⟩

/-- The opposite bank is a list of at most n vertices for each root. -/
def Banks (s : V → Bool) (n : ℕ) :=
  ∀ z, ∃ ys : List V, ys.length ≤ n ∧ (∀ y, s z ≠ s y → y ∈ ys)

variable {n : ℕ}

theorem finish (hn : Banks s n) (hc : Cross s c)
    (hr : ∀ t, s z ≠ s t → Reach c z t) : Expands s c (n-1) := by
  classical
  by_cases win : Source s c z
  · exact leaf ⟨hc, Or.inl ⟨z, win⟩⟩
  obtain ⟨w, u, t, hw, _, _, _⟩ := missing hc hr win
  obtain ⟨ys, len, hy⟩ := hn z
  have mem := hy w (hc _ hw)
  apply completeStar (n-1) (ys.erase w) (by rw [List.length_erase_of_mem mem]; omega) hc hr
  intro y opp
  by_cases e : y = w
  · exact Or.inl (e.symm ▸ hw)
  · exact Or.inr ((List.mem_erase_of_ne e).mpr (hy y opp))

/-- One current head, its unused bank and the opposite bank.
    All vertices off these lists are reachable from the current head. -/
theorem play (hn : Banks s n) (fuel : ℕ) (xs ys : List V)
    (len : xs.length + ys.length = fuel)
    (hx : ∀ x ∈ xs, s z = s x) (hy : ∀ y ∈ ys, s z ≠ s y)
    (hc : Cross s c) (cover : ∀ t, t ∈ xs ∨ t ∈ ys ∨ Reach c z t) :
    Expands s c (n-1+fuel) := by
  induction fuel generalizing z c xs ys with
  | zero =>
    have e : ys = [] := List.eq_nil_of_length_eq_zero (by omega)
    apply finish hn hc (z := z)
    intro t opp
    rcases cover t with ht | ht | ht
    · exact False.elim (opp (hx t ht))
    · simp [e] at ht
    · exact ht
  | succ fuel ih =>
    cases ys with
    | nil =>
      have done : Expands s c (n-1) := by
        apply finish hn hc (z := z)
        intro t opp
        rcases cover t with ht | ht | ht
        · exact False.elim (opp (hx t ht))
        · simp at ht
        · exact ht
      obtain ⟨L, size, ok, sums⟩ := done
      refine ⟨L, size.trans (Nat.pow_le_pow_right (by decide) (by omega)), ?_, sums⟩
      intro p hp
      obtain ⟨l, q⟩ := ok p hp
      exact ⟨l, by omega⟩
    | cons w ys =>
      have opp := hy w List.mem_cons_self
      simp only [List.length_cons] at len
      rw [← Nat.add_assoc]
      apply split opp
      · apply ih xs ys (by omega) hx (fun y h => hy y (List.mem_cons_of_mem _ h))
          (cross_add hc opp)
        intro t
        rcases cover t with ht | ht | ht
        · exact Or.inl ht
        · rcases List.mem_cons.mp ht with rfl | h
          · exact Or.inr (Or.inr (.step .root List.mem_cons_self))
          · exact Or.inr (Or.inl h)
        · exact Or.inr (Or.inr (ht.lift .root))
      · apply ih ys xs (by omega) _ _ (cross_add hc opp.symm)
        · intro t
          rcases cover t with ht | ht | ht
          · exact Or.inr (Or.inl ht)
          · rcases List.mem_cons.mp ht with rfl | h
            · exact Or.inr (Or.inr .root)
            · exact Or.inl h
          · exact Or.inr (Or.inr (ht.lift (.step .root List.mem_cons_self)))
        · intro v hv
          by_contra ne
          exact triple opp ne (hy v (List.mem_cons_of_mem _ hv)).symm rfl
        · intro v hv
          rw [← hx v hv]
          exact opp.symm

abbrev Vertex (n : ℕ) := Bool × Fin n

def bank (r : Bool) (n : ℕ) : List (Vertex n) :=
  (List.finRange n).map (fun i => (r,i))

theorem bank_mem (r : Bool) (v : Vertex n) :
    v ∈ bank r n ↔ v.1 = r := by
  rcases v with ⟨b, i⟩
  simp [bank, List.mem_finRange, eq_comm]

theorem bank_length (r : Bool) : (bank r n).length = n := by
  simp [bank]

theorem banks_square : Banks (V := Vertex n) Prod.fst n := by
  intro z
  refine ⟨bank (!z.1) n, (bank_length _).le, ?_⟩
  intro y opp
  rw [bank_mem]
  cases ez : z.1 <;> cases ey : y.1 <;> simp_all

/-- For square matrices, start at the head of the first bank. -/
theorem square (n : ℕ) (hn : 0 < n) :
    Expands (V := Vertex n) Prod.fst [] (3*n-2) := by
  obtain ⟨z, xs, e⟩ := List.exists_cons_of_ne_nil
    (show bank true n ≠ [] from List.length_pos_iff.mp (by rw [bank_length]; exact hn))
  have hz : z.1 = true := (bank_mem _ _).mp (by rw [e]; exact List.mem_cons_self)
  rw [show 3*n-2 = n-1+(2*n-1) by omega]
  apply play (z := z) banks_square (2*n-1) xs (bank false n)
  · have hx := bank_length (n := n) true
    rw [e, List.length_cons] at hx
    rw [bank_length]
    omega
  · intro x hx
    rw [hz]
    exact ((bank_mem _ _).mp (by rw [e]; exact List.mem_cons_of_mem _ hx)).symm
  · intro y hy
    rw [hz, (bank_mem _ _).mp hy]
    decide
  · intro a ha
    simp at ha
  · intro t
    cases ht : t.1 with
    | false => exact Or.inr (Or.inl ((bank_mem _ _).mpr ht))
    | true =>
      have ht' := (bank_mem _ _).mpr ht
      rw [e] at ht'
      rcases List.mem_cons.mp ht' with eq | ht'
      · exact Or.inr (Or.inr (eq.symm ▸ Reach.root))
      · exact Or.inl ht'

def orient (x : Fin n → Fin n → Bool) (u v : Vertex n) :=
  if u.1 then x u.2 v.2 else !(x v.2 u.2)

theorem orient_matrix (x : Fin n → Fin n → Bool) : Matrix Prod.fst (orient x) := by
  intro u v opp
  cases hu : u.1 <;> cases hv : v.1 <;> simp_all [orient]

def Live (p : Cube (Vertex n)) :=
  ∃ x : Fin n → Fin n → Bool, value (orient x) p = 1

theorem value_cases (p : Cube V) (f : V → V → Bool) :
    value f p = 0 ∨ value f p = 1 := by
  induction p with
  | nil => exact Or.inr rfl
  | cons e p ih =>
    rcases e with ⟨u,v⟩
    rw [value]
    split
    · exact ih
    · exact Or.inl rfl

open scoped Classical in
theorem trim (L : List (Cube (Vertex n))) (x : Fin n → Fin n → Bool) :
    total (orient x) (L.filter (fun p => decide (Live p))) = total (orient x) L := by
  induction L with
  | nil => rfl
  | cons p ps ih =>
    by_cases h : Live p
    · simp [h, total, ih]
    · have zero : value (orient x) p = 0 :=
        (value_cases p (orient x)).resolve_right (fun e => h ⟨x,e⟩)
      simp [h, total, ih, zero]

/-- One fixed list of consistent positive-unit terms over the independent cells. -/
theorem joint (n : ℕ) (hn : 0 < n) :
    ∃ L : List (Cube (Vertex n)), L.length ≤ 2^(3*n-2) ∧
      (∀ p ∈ L, Live p ∧ Legal Prod.fst p ∧ p.length ≤ 3*n-2) ∧
      ∀ x : Fin n → Fin n → Bool, total (orient x) L = 1 := by
  classical
  obtain ⟨L, len, ok, sums⟩ := square n hn
  refine ⟨L.filter (fun p => decide (Live p)), (List.length_filter_le _ _).trans len, ?_, ?_⟩
  · intro p hp
    obtain ⟨mem, live⟩ := List.mem_filter.mp hp
    exact ⟨of_decide_eq_true live, by simpa using ok p mem⟩
  · intro x
    rw [trim, sums _ (orient_matrix x)]
    rfl

#print axioms missing
#print axioms completeStar
#print axioms play
#print axioms square
#print axioms joint

end Joint
