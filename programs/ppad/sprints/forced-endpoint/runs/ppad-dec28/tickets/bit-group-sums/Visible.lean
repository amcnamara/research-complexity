import Std

/- Binary linear forms, with an explicit enumeration for finite spaces.
   Evaluation at an assignment is modelled by an additive functional.
   Observations are on translations relative to the base point of a slice. -/
namespace Visibility

variable {I J : Type}
abbrev Form (I : Type) := I → Bool
abbrev Eval (I : Type) := Form I → Bool
def zero : Form I := fun _ => false
def add (x y : Form I) : Form I := fun i => x i ^^ y i

structure Space (W : Form I → Prop) : Prop where
  empty : W zero
  join : ∀ x y, W x → W y → W (add x y)

def linear (u : Eval I) := ∀ x y, u (add x y) = (u x ^^ u y)
def kills (u : Eval I) (W : Form I → Prop) := ∀ x, W x → u x = false

structure Consistent (D : Form I → Bool → Prop) : Prop where
  empty : D zero false
  join : ∀ x y a b, D x a → D y b → D (add x y) (a ^^ b)
  valid : ∀ a, D zero a → a = false

theorem enlarge {D : Form I → Bool → Prop} (h : Consistent D)
    (v : Form I) : ∃ E, Consistent E ∧ (∀ x a, D x a → E x a) ∧ ∃ b, E v b := by
  by_cases hd : ∃ b, D v b
  · exact ⟨D, h, fun _ _ ha => ha, hd⟩
  let E := fun x a => D x a ∨ D (add x v) a
  have zz : add v v = zero := by funext i; simp [add, zero]
  refine ⟨E, ⟨.inl h.empty, ?_, ?_⟩, fun _ _ ha => .inl ha, false, .inr (zz.symm ▸ h.empty)⟩
  · intro x y a b hx hy
    rcases hx with hx | hx <;> rcases hy with hy | hy
    · exact .inl (h.join _ _ _ _ hx hy)
    · right
      have e : add (add x y) v = add x (add y v) := by
        funext i; simp [add, Bool.xor_assoc]
      rw [e]
      exact h.join _ _ _ _ hx hy
    · right
      have e : add (add x y) v = add (add x v) y := by
        funext i; unfold add; cases x i <;> cases y i <;> cases v i <;> decide
      rw [e]
      exact h.join _ _ _ _ hx hy
    · left
      have e : add x y = add (add x v) (add y v) := by
        funext i; unfold add; cases x i <;> cases y i <;> cases v i <;> decide
      rw [e]
      exact h.join _ _ _ _ hx hy
  · intro a ha
    rcases ha with ha | ha
    · exact h.valid _ ha
    · have e : add zero v = v := by funext i; simp [add, zero]
      rw [e] at ha
      exact (hd ⟨a, ha⟩).elim

theorem extendSome {D : Form I → Bool → Prop} (h : Consistent D) (l : List (Form I)) :
    ∃ E, Consistent E ∧ (∀ x a, D x a → E x a) ∧ ∀ x ∈ l, ∃ a, E x a := by
  induction l with
  | nil => exact ⟨D, h, fun _ _ ha => ha, by simp⟩
  | cons v l ih =>
    obtain ⟨B, hb, sub, covered⟩ := ih
    obtain ⟨E, he, more, atv⟩ := enlarge hb v
    refine ⟨E, he, fun x a ha => more _ _ (sub x a ha), ?_⟩
    intro x hx
    rcases List.mem_cons.mp hx with rfl | hx
    · exact atv
    · obtain ⟨a, ha⟩ := covered x hx
      exact ⟨a, more _ _ ha⟩

theorem extendAll {D : Form I → Bool → Prop} (h : Consistent D)
    (l : List (Form I)) (all : ∀ x, x ∈ l) :
    ∃ u : Eval I, linear u ∧ ∀ x a, D x a → u x = a := by
  obtain ⟨E, he, sub, covered⟩ := extendSome h l
  have ex (x : Form I) := covered x (all x)
  let u := fun x => Classical.choose (ex x)
  have hu (x : Form I) : E x (u x) := Classical.choose_spec (ex x)
  have uniq (x : Form I) (a : Bool) (ha : E x a) : u x = a := by
    have hh := he.join _ _ _ _ (hu x) ha
    have zz : add x x = zero := by funext i; simp [add, zero]
    rw [zz] at hh
    have e := he.valid _ hh
    revert e
    cases u x <;> cases a <;> decide
  exact ⟨u, fun x y => uniq _ _ (he.join _ _ _ _ (hu x) (hu y)),
    fun x a ha => uniq x a (sub x a ha)⟩


/-- On one port, a change preserving the common observations and the
    detectable true equations agrees with a change on the true slice. -/
theorem port {K C R : Form I → Prop} (k : Space K) (c : Space C) (r : Space R)
    (u : Eval I) (lu : linear u) (uc : kills u C)
    (seen : ∀ x y, C x → R y → K (add x y) → u (add x y) = false)
    (l : List (Form I)) (all : ∀ x, x ∈ l) :
    ∃ v, linear v ∧ kills v K ∧ kills v C ∧ ∀ x, R x → v x = u x := by
  let D := fun x a => ∃ xk xc xr, K xk ∧ C xc ∧ R xr ∧
    x = add xk (add xc xr) ∧ a = u xr
  have z : u zero = false := uc _ c.empty
  have hz (x : Form I) : add zero x = x := by funext i; simp [add, zero]
  have hz' (x : Form I) : add x zero = x := by funext i; simp [add, zero]
  have ok : Consistent D := by
    constructor
    · exact ⟨_, _, _, k.empty, c.empty, r.empty, by rw [hz, hz], z.symm⟩
    · rintro x y a b ⟨xk, xc, xr, hk, hc, hr, rfl, rfl⟩
        ⟨yk, yc, yr, gk, gc, gr, rfl, rfl⟩
      refine ⟨_, _, _, k.join _ _ hk gk, c.join _ _ hc gc, r.join _ _ hr gr, ?_,
        (lu _ _).symm⟩
      funext i
      unfold add
      simp only [Bool.xor_assoc, Bool.xor_left_comm, Bool.xor_comm]
    · rintro a ⟨xk, xc, xr, hk, hc, hr, h, rfl⟩
      have eq : xk = add xc xr := by
        funext i
        have hi := congrFun h i
        change false = (xk i ^^ add xc xr i) at hi
        revert hi
        cases xk i <;> cases add xc xr i <;> decide
      rw [eq] at hk
      have e := seen _ _ hc hr hk
      simpa [lu _ _, uc xc hc] using e
  obtain ⟨v, lv, ext⟩ := extendAll ok l all
  refine ⟨v, lv, ?_, ?_, ?_⟩
  · exact fun x hx => ext _ _ ⟨_, _, _, hx, c.empty, r.empty, by rw [hz, hz'], z.symm⟩
  · exact fun x hx => ext _ _ ⟨_, _, _, k.empty, hx, r.empty, by rw [hz, hz'], z.symm⟩
  · exact fun x hx => ext _ _ ⟨_, _, _, k.empty, c.empty, hx, by rw [hz, hz], rfl⟩

/-- Marked values are written as the existence of a controlling input.
    Every controlling gate on the slice has one common firing input.
    A noncontrolling gate may use a different true assignment at each port. -/
def on (f : Nat → J → Eval I → Prop) (i : Nat) (u : Eval I) := ∃ j, f i j u

def slice (K C : Form I → Prop) (v : Eval I) := linear v ∧ kills v K ∧ kills v C

theorem marks {K C : Form I → Prop} (R : Nat → J → Form I → Prop)
    (f : Nat → J → Eval I → Prop)
    (locality : ∀ i j u v, (∀ x, R i j x → v x = u x) →
      (∀ t, t < i → (on f t u ↔ on f t v)) → (f i j u ↔ f i j v))
    (fixed : ∀ i, (∀ v, slice K C v → ¬on f i v) ∨
      ∃ j, ∀ v, slice K C v → f i j v)
    (u : Eval I) (matchPort : ∀ i j, ∃ v, slice K C v ∧ ∀ x, R i j x → v x = u x)
    (i : Nat) : ∀ v, slice K C v → (on f i u ↔ on f i v) := by
  induction i using Nat.strongRecOn with
  | ind i ih =>
    have matchAt (j : J) : ∃ w, slice K C w ∧ (f i j u ↔ f i j w) := by
      obtain ⟨w, hw, same⟩ := matchPort i j
      exact ⟨w, hw, locality _ _ _ _ same (fun t ht => ih t ht w hw)⟩
    intro v hv
    rcases fixed i with none | ⟨j, fires⟩
    · have nu : ¬ on f i u := by
        rintro ⟨j, hj⟩
        obtain ⟨w, hw, atw⟩ := matchAt j
        exact none w hw ⟨j, atw.mp hj⟩
      exact iff_of_false nu (none v hv)
    · obtain ⟨w, hw, atw⟩ := matchAt j
      exact iff_of_true ⟨j, atw.mpr (fires w hw)⟩ ⟨j, fires v hv⟩

#print axioms extendAll
#print axioms port
#print axioms marks


theorem separate {K C B : Form I → Prop} (k : Space K) (c : Space C) (b : Space B)
    (sub : ∀ x, B x → K x) (shared : ∀ x, C x → K x → B x)
    (d : Form I) (hd : K d) (miss : ¬ B d)
    (l : List (Form I)) (all : ∀ x, x ∈ l) :
    ∃ u, linear u ∧ kills u C ∧ kills u B ∧ u d = true := by
  let bit := fun a : Bool => if a then d else zero
  let D := fun x a => ∃ y z, C y ∧ B z ∧ x = add y (add z (bit a))
  have hz (x : Form I) : add zero x = x := by funext i; simp [add, zero]
  have hz' (x : Form I) : add x zero = x := by funext i; simp [add, zero]
  have ok : Consistent D := by
    constructor
    · exact ⟨_, _, c.empty, b.empty, by rw [hz, hz]; rfl⟩
    · rintro x y a e ⟨xc, xb, hc, hb, rfl⟩ ⟨yc, yb, gc, gb, rfl⟩
      refine ⟨_, _, c.join _ _ hc gc, b.join _ _ hb gb, ?_⟩
      have hbit : bit (a ^^ e) = add (bit a) (bit e) := by
        funext i
        cases a <;> cases e <;> simp [bit, add, zero]
      rw [hbit]
      funext i
      unfold add
      simp only [Bool.xor_assoc, Bool.xor_left_comm, Bool.xor_comm]
    · rintro a ⟨y, z, hy, hzb, eq⟩
      cases a with
      | false => rfl
      | true =>
        change zero = add y (add z d) at eq
        have ey : y = add z d := by
          funext i
          have e := congrFun eq i
          change false = (y i ^^ add z d i) at e
          revert e
          cases y i <;> cases add z d i <;> decide
        rw [ey] at hy
        have h := shared _ hy (k.join _ _ (sub z hzb) hd)
        have eqd : add z (add z d) = d := by funext i; simp [add]
        exact (miss (eqd ▸ b.join _ _ hzb h)).elim
  obtain ⟨u, lu, ext⟩ := extendAll ok l all
  exact ⟨u, lu,
    fun x hx => ext _ false ⟨_, _, hx, b.empty, by rw [hz]; exact (hz' x).symm⟩,
    fun x hx => ext _ false ⟨_, _, c.empty, hx, by rw [hz]; exact (hz' x).symm⟩,
    ext _ true ⟨_, _, c.empty, b.empty, by rw [hz, hz]; rfl⟩⟩

/-- Every subspace of true relations containing those visible at a port
    modulo the shared observations contains all true relations. -/
theorem necessary {K C B : Form I → Prop} (k : Space K) (c : Space C) (b : Space B)
    (sub : ∀ x, B x → K x) (shared : ∀ x, C x → K x → B x)
    (R : Nat → J → Form I → Prop) (rs : ∀ i j, Space (R i j))
    (visible : ∀ i j x y, C x → R i j y → K (add x y) → B (add x y))
    (f : Nat → J → Eval I → Prop)
    (locality : ∀ i j u v, (∀ x, R i j x → v x = u x) →
      (∀ t, t < i → (on f t u ↔ on f t v)) → (f i j u ↔ f i j v))
    (fixed : ∀ i, (∀ v, slice K C v → ¬on f i v) ∨
      ∃ j, ∀ v, slice K C v → f i j v)
    (out : Nat) (accept : on f out (fun _ => false))
    (sound : ∀ u, linear u → kills u C → on f out u → kills u K)
    (l : List (Form I)) (all : ∀ x, x ∈ l) :
    ∀ d, K d → B d := by
  intro d hd
  apply Classical.byContradiction
  intro miss
  obtain ⟨u, lu, uc, ub, ud⟩ := separate k c b sub shared d hd miss l all
  have matchPort (i : Nat) (j : J) :
      ∃ v, slice K C v ∧ ∀ x, R i j x → v x = u x := by
    obtain ⟨v, lv, vk, vc, eq⟩ := port k c (rs i j) u lu uc
      (fun x y hx hy hk => ub _ (visible i j x y hx hy hk)) l all
    exact ⟨v, ⟨lv, vk, vc⟩, eq⟩
  have base : slice K C (fun _ => false) :=
    ⟨fun _ _ => rfl, fun _ _ => rfl, fun _ _ => rfl⟩
  have same := marks R f locality fixed u matchPort out _ base
  have h := sound u lu uc (same.mpr accept) d hd
  rw [ud] at h
  contradiction

#print axioms separate
#print axioms necessary

end Visibility
