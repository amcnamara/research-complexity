import Std

/- One product, one inherited assignment. Wires supplied by the child tables
   are free to read. A scope is a syntactic upper bound, including canceled
   variables. Truth values use addition and multiplication in F₂. -/
namespace ProductCheck

abbrev Scope := Nat → Prop
abbrev Point := Nat → Bool

structure Wire where
  vars : Scope
  val : Point → Bool

def union (l r : Scope) : Scope := fun i => l i ∨ r i
def input (x : Nat) : Wire := ⟨fun i => i = x, fun b => b x⟩
def add (l r : Wire) : Wire := ⟨union l.vars r.vars, fun b => l.val b ^^ r.val b⟩
def mul (l r : Wire) : Wire := ⟨union l.vars r.vars, fun b => l.val b && r.val b⟩

/-- Derivations of a local circuit with a stated binary gate count.
At a split, the low output feeds both sums. -/
inductive Build (port : Wire → Prop) : Nat → Wire → Prop where
  | pair {l r} : port l → port r → (∀ i, l.vars i → ¬r.vars i) →
      Build port 1 (mul l r)
  | split {n m lo hi} (x : Nat) : Build port n lo → Build port m hi →
      ¬(add lo hi).vars x →
      Build port (n + m + 3) (add lo (mul (input x) (add lo hi)))

/-- The assignment outside this child's scope is irrelevant. -/
def Correct (U fixed : Scope) (f : Point → Bool) (a : Point) (w : Wire) : Prop :=
  (∀ i, w.vars i → U i ∧ ¬fixed i) ∧
  (∀ b : Point, (∀ i, U i → fixed i → b i = a i) → w.val b = f b)

def remaining (bound : Scope) (xs : List Nat) : Scope :=
  fun i => bound i ∧ i ∉ xs

def put (a : Point) (x : Nat) (t : Bool) : Point :=
  fun i => if i = x then t else a i

/-- 'bound' covers the intersection and 'xs' lists the names to give back.
In the application these are S ∪ O and O ∖ S respectively. -/
theorem assemble (L R bound : Scope) (f g : Point → Bool) (port : Wire → Prop)
    (cover : ∀ i, L i → R i → bound i)
    (children : ∀ a, ∃ l r, port l ∧ port r ∧
      Correct L bound f a l ∧ Correct R bound g a r)
    (xs : List Nat) (unique : xs.Nodup)
    (inside : ∀ i ∈ xs, bound i ∧ union L R i) (a : Point) :
    ∃ w, Build port (4 * 2 ^ xs.length - 3) w ∧
      Correct (union L R) (remaining bound xs) (fun b => f b && g b) a w := by
  induction xs generalizing a with
  | nil =>
    obtain ⟨l, r, pl, pr, ⟨sl, el⟩, sr, er⟩ := children a
    refine ⟨mul l r, Build.pair pl pr ?_, ?_, ?_⟩
    · exact fun i hl hr => (sl i hl).2 (cover i (sl i hl).1 (sr i hr).1)
    · intro i hi
      rcases hi with hl | hr
      · exact ⟨Or.inl (sl i hl).1, fun h => (sl i hl).2 h.1⟩
      · exact ⟨Or.inr (sr i hr).1, fun h => (sr i hr).2 h.1⟩
    · intro b hb
      have left := el b (fun i hi h => hb i (.inl hi) ⟨h, by simp⟩)
      have right := er b (fun i hi h => hb i (.inr hi) ⟨h, by simp⟩)
      simp [mul, left, right]
  | cons x xs ih =>
    obtain ⟨fresh, nodup⟩ := List.nodup_cons.mp unique
    obtain ⟨hx, ux⟩ := inside x (by simp)
    have recStep := ih nodup (fun i hi => inside i (List.mem_cons_of_mem _ hi))
    obtain ⟨lo, bl, sl, el⟩ := recStep (put a x false)
    obtain ⟨hi, bh, sh, eh⟩ := recStep (put a x true)
    have missing : ¬(add lo hi).vars x := by
      rintro (h | h)
      · exact (sl x h).2 ⟨hx, fresh⟩
      · exact (sh x h).2 ⟨hx, fresh⟩
    have cost : 4 * 2 ^ (x :: xs).length - 3 =
        (4 * 2 ^ xs.length - 3) + (4 * 2 ^ xs.length - 3) + 3 := by
      have : 0 < 2 ^ xs.length := Nat.pow_pos (by decide)
      rw [List.length_cons, Nat.pow_succ]
      omega
    rw [cost]
    refine ⟨_, Build.split x bl bh missing, ?_, ?_⟩
    · intro i h
      have weaken : remaining bound (x :: xs) i → remaining bound xs i :=
        fun h => ⟨h.1, fun m => h.2 (List.mem_cons_of_mem _ m)⟩
      rcases h with h | h | h | h
      · exact ⟨(sl i h).1, fun k => (sl i h).2 (weaken k)⟩
      · change i = x at h
        subst i
        exact ⟨ux, fun k => k.2 (by simp)⟩
      · exact ⟨(sl i h).1, fun k => (sl i h).2 (weaken k)⟩
      · exact ⟨(sh i h).1, fun k => (sh i h).2 (weaken k)⟩
    · intro b hb
      have restrictTo (t : Bool) (ht : b x = t) :
          ∀ i, union L R i → remaining bound xs i → b i = put a x t i := by
        intro i ui k
        by_cases e : i = x
        · simp [put, e, ht]
        · have eq := hb i ui ⟨k.1, by simp [e, k.2]⟩
          simp [put, e, eq]
      cases h : b x with
      | false => simp [add, mul, input, h, el b (restrictTo false h)]
      | true => simp [add, mul, input, h, eh b (restrictTo true h)]

#print axioms assemble
end ProductCheck
