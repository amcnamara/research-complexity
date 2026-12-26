import Std.Tactic

/- The pivotal counting and certificate steps for a shorter monotone vector.
   All probabilities use integer counts on a list of chains. -/
namespace FullPivots
noncomputable section

variable {I O C A B : Type}

def total (xs : List A) (f : A → Nat) : Nat :=
  xs.foldr (fun x a => f x + a) 0

@[simp] theorem nil (f : A → Nat) : total [] f = 0 := rfl
@[simp] theorem cons (x : A) (xs : List A) (f : A → Nat) :
    total (x :: xs) f = f x + total xs f := rfl

theorem total_add (xs : List A) (f g : A → Nat) :
    total xs (fun x => f x + g x) = total xs f + total xs g := by
  induction xs with
  | nil => rfl
  | cons x xs ih => simp only [cons, ih]; omega

theorem exchange (xs : List A) (ys : List B) (f : A → B → Nat) :
    total xs (fun x => total ys (f x)) =
    total ys (fun y => total xs (fun x => f x y)) := by
  induction xs with
  | nil =>
    simp only [nil]
    induction ys with
    | nil => rfl
    | cons y ys ih => rw [cons, Nat.zero_add]; exact ih
  | cons x xs ih => simp only [cons, total_add, ih]

theorem upper (xs : List A) (f : A → Nat) (k : Nat)
    (h : ∀ x ∈ xs, f x ≤ k) : total xs f ≤ xs.length * k := by
  induction xs with
  | nil => simp
  | cons x xs ih =>
    have := ih (fun y hy => h y (by simp [hy]))
    have := h x (by simp)
    rw [cons, List.length_cons, Nat.add_mul, Nat.one_mul]
    omega

theorem has_zero (xs : List A) (f : A → Nat) (h : total xs f < xs.length) :
    ∃ x ∈ xs, f x = 0 := by
  induction xs with
  | nil => simp at h
  | cons x xs ih =>
    rw [cons, List.length_cons] at h
    by_cases hx : f x = 0
    · exact ⟨x, by simp, hx⟩
    obtain ⟨y,hy,eq⟩ := ih (by omega)
    exact ⟨y, by simp [hy], eq⟩

theorem zero_all (xs : List A) (f : A → Nat) (h : total xs f = 0) :
    ∀ x ∈ xs, f x = 0 := by
  induction xs with
  | nil => simp
  | cons x xs ih =>
    rw [cons] at h
    intro y hy
    rcases List.mem_cons.mp hy with e | e
    · subst y; omega
    exact ih (by omega) y e

theorem one_step (xs : List I) (nd : xs.Nodup) (f : I → Nat)
    (unit : ∀ i, f i ≤ 1)
    (unique : ∀ i j, i ≠ j → f i = 0 ∨ f j = 0) : total xs f ≤ 1 := by
  induction xs with
  | nil => simp
  | cons i xs ih =>
    obtain ⟨absent,n⟩ := List.nodup_cons.mp nd
    by_cases h : f i = 0
    · simpa [h] using ih n
    have z := upper xs f 0 (by
      intro j hj
      have d : i ≠ j := fun e => absent (e ▸ hj)
      exact Nat.le_of_eq ((unique i j d).resolve_left h))
    rw [Nat.mul_zero] at z
    rw [cons]
    have := unit i
    omega

abbrev Word (I : Type) := I → Bool

def below (a b : Word I) : Prop := ∀ i, a i = true → b i = true

def flip (a : Word I) (i : I) (v : Bool) : Word I := by
  classical
  exact fun j => if j = i then v else a j

structure Chain (I : Type) where
  ctx : I → Word I
  ordered : ∀ i j, i ≠ j →
    below (flip (ctx i) i true) (flip (ctx j) j false) ∨
    below (flip (ctx j) j true) (flip (ctx i) i false)

def inc (f : Word I → Bool) := ∀ a b, below a b → f a = true → f b = true

def hit (f : Word I → Bool) (c : Chain I) (i : I) : Nat :=
  if f (flip (c.ctx i) i false) = f (flip (c.ctx i) i true) then 0 else 1

theorem change (f : Word I → Bool) (m : inc f) (c : Chain I) (i : I)
    (h : hit f c i ≠ 0) :
    f (flip (c.ctx i) i false) = false ∧ f (flip (c.ctx i) i true) = true := by
  have le : below (flip (c.ctx i) i false) (flip (c.ctx i) i true) := by
    intro j; unfold flip; split <;> simp
  have := m _ _ le
  unfold hit at h
  cases e : f (flip (c.ctx i) i false) <;>
    cases d : f (flip (c.ctx i) i true) <;> simp_all

theorem capacity (xs : List I) (nd : xs.Nodup) (f : Word I → Bool)
    (m : inc f) (c : Chain I) : total xs (hit f c) ≤ 1 := by
  apply one_step xs nd
  · intro i; unfold hit; split <;> decide
  intro i j d
  by_cases hi : hit f c i = 0
  · exact Or.inl hi
  by_cases hj : hit f c j = 0
  · exact Or.inr hj
  obtain ⟨a,b⟩ := change _ m _ _ hi
  obtain ⟨e,g⟩ := change _ m _ _ hj
  rcases c.ordered i j d with h | h
  · have := m _ _ h b; simp [e] at this
  · have := m _ _ h g; simp [a] at this

def cost (cs : List (Chain I)) (f : Word I → Bool) (i : I) : Nat :=
  total cs (fun c => hit f c i)

def charge (cs : List (Chain I)) (os : List O) (F : O → Word I → Bool) (i : I) :=
  total os (fun o => cost cs (F o) i)

theorem count_bound (xs : List I) (f : I → Nat) (k : Nat) :
    xs.length * k ≤ total xs f + (xs.filter (fun i => decide (f i < k))).length * k := by
  induction xs with
  | nil => simp
  | cons i xs ih =>
    rw [cons, List.length_cons, Nat.add_mul, Nat.one_mul, List.filter_cons]
    split
    · rw [List.length_cons, Nat.add_mul, Nat.one_mul]; omega
    · rename_i h; simp at h; omega

/-- Every chain witnesses at most one change per slot. Count low total charge. -/
theorem many (xs : List I) (nd : xs.Nodup) (cs : List (Chain I)) (pos : 0 < cs.length)
    (os : List O) (F : O → Word I → Bool) (hf : ∀ o ∈ os, inc (F o)) :
    xs.length ≤ os.length +
      (xs.filter (fun i => decide (charge cs os F i < cs.length))).length := by
  have hi : total xs (charge cs os F) ≤ os.length * cs.length := by
    unfold charge
    rw [exchange xs os (fun i o => cost cs (F o) i)]
    apply upper
    intro o ho
    unfold cost
    rw [exchange xs cs (fun i c => hit (F o) c i)]
    simpa using upper cs (fun c => total xs (hit (F o) c)) 1
      (fun c _ => capacity xs nd _ (hf o ho) c)
  apply Nat.le_of_mul_le_mul_right _ pos
  rw [Nat.add_mul]
  exact Nat.le_trans (count_bound xs _ _) (Nat.add_le_add_right hi _)

theorem no_change (cs : List (Chain I)) (os : List O) (F : O → Word I → Bool) (i : I)
    (lo : charge cs os F i < cs.length) :
    ∃ a : Word I, ∀ o ∈ os, F o (flip a i false) = F o (flip a i true) := by
  unfold charge cost at lo
  rw [exchange os cs (fun o c => hit (F o) c i)] at lo
  obtain ⟨c, _, hz⟩ := has_zero _ _ lo
  refine ⟨c.ctx i, ?_⟩
  intro o ho
  have h := zero_all _ _ hz o ho
  simpa [hit] using h

def reads (f : Word I → Bool) (s : List I) :=
  ∀ a b : Word I, (∀ j ∈ s, a j = b j) → f a = f b

def relevant (f : Word I → Bool) (i : I) : Prop :=
  ∃ a, f (flip a i false) ≠ f (flip a i true)

open Classical in
theorem local_cost (cs : List (Chain I)) (os : List O) (F : O → Word I → Bool)
    (i : I) (K : Nat)
    (minCost : ∀ o ∈ os, relevant (F o) i → cs.length ≤ cost cs (F o) i * K) :
    (os.filter (fun o => decide (relevant (F o) i))).length * cs.length ≤
      charge cs os F i * K := by
  induction os with
  | nil => simp [charge]
  | cons o os ih =>
    specialize ih (fun j hj => minCost j (by simp [hj]))
    unfold charge at *
    rw [List.filter_cons, cons, Nat.add_mul]
    split
    · rename_i h
      have := minCost o (by simp) (of_decide_eq_true h)
      rw [List.length_cons, Nat.add_mul, Nat.one_mul]
      omega
    · omega

theorem measure (os : List O) (S : O → List I) (r : Nat) (small : ∀ o ∈ os, (S o).length ≤ r) :
    (os.flatMap S).length ≤ os.length * r := by
  induction os with
  | nil => simp
  | cons o os ih =>
    have := ih (fun j hj => small j (by simp [hj]))
    have := small o (by simp)
    rw [List.flatMap_cons, List.length_append, List.length_cons, Nat.add_mul, Nat.one_mul]
    omega

/-- From the incidence lower bound 1/K and support size r, a low-charge
    position can be masked by fixing at most K*r *other* free positions. -/
theorem mask (cs : List (Chain I)) (os : List O) (F : O → Word I → Bool)
    (i : I) (K r : Nat) (S : O → List I)
    (minCost : ∀ o ∈ os, relevant (F o) i → cs.length ≤ cost cs (F o) i * K)
    (small : ∀ o ∈ os, (S o).length ≤ r)
    (supports : ∀ o ∈ os, reads (F o) (S o))
    (lo : charge cs os F i < cs.length) :
    ∃ (a : Word I) (D : List I), i ∉ D ∧ D.length ≤ K * r ∧
      ∀ b : Word I, (∀ j ∈ D, a j = b j) →
        ∀ o ∈ os, F o (flip b i false) = F o (flip b i true) := by
  classical
  let active := os.filter (fun o => decide (relevant (F o) i))
  have count : active.length ≤ K := by
    have le := local_cost cs os F i K minCost
    apply Nat.le_of_mul_le_mul_right _ (Nat.zero_lt_of_lt lo)
    rw [Nat.mul_comm K]
    exact Nat.le_trans le (Nat.mul_le_mul_right K (Nat.le_of_lt lo))
  obtain ⟨a, eq⟩ := no_change cs os F i lo
  let D := (active.flatMap S).filter (fun j => decide (j ≠ i))
  refine ⟨a,D,by simp [D], ?_, ?_⟩
  · apply Nat.le_trans (List.length_filter_le _ _)
    apply Nat.le_trans (measure active S r ?_) (Nat.mul_le_mul_right r count)
    intro o ho
    exact small o (List.mem_filter.mp ho).1
  intro b agree o ho
  by_cases rel : relevant (F o) i
  · have mem : o ∈ active := List.mem_filter.mpr ⟨ho, decide_eq_true rel⟩
    have same (v : Bool) : F o (flip a i v) = F o (flip b i v) := by
      apply supports o ho
      intro j hj
      by_cases e : j = i
      · simp [flip,e]
      have h : j ∈ D :=
        List.mem_filter.mpr ⟨List.mem_flatMap.mpr ⟨o,mem,hj⟩,decide_eq_true e⟩
      simp [flip,e,agree j h]
    exact (same false).symm.trans ((eq o ho).trans (same true))
  · exact Classical.byContradiction (fun e => rel ⟨b,e⟩)

#print axioms capacity
#print axioms many
#print axioms no_change
#print axioms mask

end
end FullPivots
