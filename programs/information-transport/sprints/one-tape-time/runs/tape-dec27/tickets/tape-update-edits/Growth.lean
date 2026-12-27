import Std

/- A directed graph on ordered cells. Multiplicity in an adjacency list
   is harmless. The bound at a cut counts different landing sites, so
   a walk can be very long in physical distance. -/
namespace EditGrowth

abbrev Graph := Int → List Int

def Cross (b x y : Int) : Prop :=
  (x ≤ b ∧ b < y) ∨ (y ≤ b ∧ b < x)

def Cap (g : Graph) (k : Nat) : Prop :=
  ∀ b, ∃ l : List Int, l.length ≤ k ∧
    ∀ x y, y ∈ g x → Cross b x y → y ∈ l

def Degree (g : Graph) (d : Nat) := ∀ x, (g x).length ≤ d

def ball (g : Graph) : Nat → Int → List Int
  | 0, s => [s]
  | r+1, s => s :: (g s).flatMap (ball g r)

variable {g : Graph} {r k d : Nat} {s y : Int}

theorem center (g : Graph) (r : Nat) (s : Int) : s ∈ ball g r s := by
  cases r <;> simp [ball]

private theorem more (h : y ∈ ball g r s) : y ∈ ball g (r+1) s := by
  induction r generalizing s with
  | zero =>
    simp [ball] at h
    exact h ▸ center g 1 s
  | succ r ih =>
    rw [ball, List.mem_cons, List.mem_flatMap] at h
    rw [ball, List.mem_cons, List.mem_flatMap]
    rcases h with a | ⟨z,hz,w⟩
    · exact .inl a
    exact .inr ⟨z,hz,ih w⟩

private theorem extremes (xs : List Int) (ne : xs ≠ []) :
    ∃ l ∈ xs, ∃ h ∈ xs, ∀ z ∈ xs, l ≤ z ∧ z ≤ h := by
  induction xs with
  | nil => contradiction
  | cons a xs ih =>
    by_cases empty : xs = []
    · simp [empty]
    obtain ⟨l,hl,h,hh,b⟩ := ih empty
    refine ⟨min a l, ?_, max a h, ?_, ?_⟩
    · by_cases t : a ≤ l
      · simp [Int.min_eq_left t]
      · simp [Int.min_eq_right (show l ≤ a by omega), hl]
    · by_cases t : h ≤ a
      · simp [Int.max_eq_left t]
      · simp [Int.max_eq_right (show a ≤ h by omega), hh]
    intro z hz
    rcases List.mem_cons.mp hz with eq | hz
    · omega
    have := b z hz
    omega

/-- A path to y supplies a list of at most r destinations which includes
    a landing across every boundary separating s from y. -/
theorem pathCuts (p : y ∈ ball g r s) :
    ∃ l : List Int, l.length ≤ r ∧ ∀ b, Cross b s y →
      ∃ x z, z ∈ g x ∧ Cross b x z ∧ z ∈ l := by
  induction r generalizing s with
  | zero =>
    simp [ball] at p
    exact ⟨[], Nat.le_refl 0, fun b h => by unfold Cross at h; omega⟩
  | succ r ih =>
    rw [ball, List.mem_cons, List.mem_flatMap] at p
    rcases p with eq | ⟨z,hz,w⟩
    · exact ⟨[], Nat.zero_le _, fun b h => by unfold Cross at h; omega⟩
    obtain ⟨l,hl,cuts⟩ := ih w
    refine ⟨z::l, by simpa, ?_⟩
    intro b c
    by_cases first : Cross b s z
    · exact ⟨s,z,hz,first,List.mem_cons_self⟩
    obtain ⟨u,v,e,cut,inL⟩ := cuts b (by unfold Cross at *; omega)
    exact ⟨u,v,e,cut,List.mem_cons_of_mem _ inL⟩

def within (g : Graph) (lo hi : Int) (sp : List Int) : Graph :=
  fun x => if lo ≤ x ∧ x ≤ hi then
      (g x).filter (fun z => decide (lo ≤ z ∧ z ≤ hi ∧ z ∉ sp))
    else []

theorem memWithin {lo hi x z : Int} {sp : List Int} :
    z ∈ within g lo hi sp x ↔
      lo ≤ x ∧ x ≤ hi ∧ z ∈ g x ∧ lo ≤ z ∧ z ≤ hi ∧ z ∉ sp := by
  by_cases h : lo ≤ x ∧ x ≤ hi
  · simp [within,h,h.1,h.2]
  · simp [within,h]
    omega

theorem dropCap {lo hi : Int} {sp : List Int} (cap : Cap g (k+1))
    (cut : ∀ b, lo ≤ b → b < hi → ∃ x z, z ∈ g x ∧ Cross b x z ∧ z ∈ sp) :
    Cap (within g lo hi sp) k := by
  intro b
  by_cases inside : lo ≤ b ∧ b < hi
  · obtain ⟨l,hl,cover⟩ := cap b
    obtain ⟨u,v,hv,hx,inSp⟩ := cut b inside.1 inside.2
    refine ⟨l.erase v, ?_, ?_⟩
    · rw [List.length_erase_of_mem (cover u v hv hx)]
      omega
    intro x y edge crossed
    obtain ⟨_,_,e,_,_,outside⟩ := memWithin.mp edge
    have ne : y ≠ v := fun eq => outside (eq ▸ inSp)
    exact (List.mem_erase_of_ne ne).mpr (cover x y e crossed)
  refine ⟨[], Nat.zero_le _, ?_⟩
  intro x y edge crossed
  have := memWithin.mp edge
  unfold Cross at crossed
  omega

/-- If a path does not avoid sp, use its last departure from sp. -/
theorem departure {lo hi : Int} (sp : List Int)
    (inside : ∀ x ∈ ball g r s, lo ≤ x ∧ x ≤ hi)
    (p : y ∈ ball g r s) :
    y ∈ sp ∨ (s ∉ sp ∧ y ∈ ball (within g lo hi sp) r s) ∨
    ∃ x ∈ sp, ∃ z ∈ g x, y ∈ ball (within g lo hi sp) r z := by
  induction r generalizing s with
  | zero =>
    simp [ball] at p
    subst y
    by_cases h : s ∈ sp
    · exact .inl h
    exact .inr (.inl ⟨h,center _ _ _⟩)
  | succ r ih =>
    have hs := inside _ (center g (r+1) s)
    rw [ball, List.mem_cons, List.mem_flatMap] at p
    rcases p with eq | ⟨z,hz,tail⟩
    · subst y
      by_cases h : s ∈ sp
      · exact .inl h
      exact .inr (.inl ⟨h,center _ _ _⟩)
    have next : ∀ x ∈ ball g r z, lo ≤ x ∧ x ≤ hi := by
      intro x h
      apply inside
      rw [ball, List.mem_cons, List.mem_flatMap]
      exact .inr ⟨z,hz,h⟩
    rcases ih next tail with h | ⟨nz,w⟩ | ⟨x,hx,u,hu,w⟩
    · exact .inl h
    · by_cases inSp : s ∈ sp
      · exact .inr (.inr ⟨s,inSp,z,hz,more w⟩)
      have zz := next _ (center g r z)
      refine .inr (.inl ⟨inSp,?_⟩)
      rw [ball, List.mem_cons, List.mem_flatMap]
      exact .inr ⟨z,memWithin.mpr ⟨hs.1,hs.2,hz,zz.1,zz.2,nz⟩,w⟩
    · exact .inr (.inr ⟨x,hx,u,hu,more w⟩)

private theorem combine (p : Int → Int → Prop) (m : Nat) (xs : List Int)
    (part : ∀ x, ∃ ys : List Int, ys.length ≤ m ∧ ∀ y, p x y → y ∈ ys) :
    ∃ zs : List Int, zs.length ≤ xs.length * m ∧
      ∀ x ∈ xs, ∀ y, p x y → y ∈ zs := by
  induction xs with
  | nil => exact ⟨[], by simp, by simp⟩
  | cons a l ih =>
    obtain ⟨ys,hy,cy⟩ := part a
    obtain ⟨zs,hz,cz⟩ := ih
    refine ⟨ys ++ zs, ?_, ?_⟩
    · rw [List.length_append, List.length_cons, Nat.succ_mul]
      omega
    intro x hx y hy
    rcases List.mem_cons.mp hx with eq | hl
    · subst x
      exact List.mem_append.mpr (.inl (cy y hy))
    exact List.mem_append.mpr (.inr (cz x hl y hy))

def bound (d r : Nat) : Nat → Nat
  | 0 => 1
  | c+1 => (2*r+1) * (1 + d * bound d r c)

/-- A cap on distinct landing sites gives a polynomial-size cover of all
    positions reachable in r jumps. No bound on the jump lengths, the
    incoming degree, or the number of paths is assumed. -/
theorem growth (g : Graph) (d r k : Nat) (deg : Degree g d) (cap : Cap g k)
    (s : Int) :
    ∃ out : List Int, out.length ≤ bound d r k ∧
      ∀ y ∈ ball g r s, y ∈ out := by
  induction k generalizing g s with
  | zero =>
    refine ⟨[s], by simp [bound], ?_⟩
    intro y path
    by_cases eq : y = s
    · simp [eq]
    obtain ⟨_,_,crossed⟩ := pathCuts path
    obtain ⟨x,z,e,b,_⟩ := crossed (min s y) (by unfold Cross; omega)
    obtain ⟨l,hl,h⟩ := cap (min s y)
    have := h x z e b
    have empty := List.eq_nil_of_length_eq_zero (show l.length = 0 by omega)
    simp [empty] at this
  | succ k ih =>
    obtain ⟨lo,plo,hi,phi,inside⟩ := extremes (ball g r s)
      (List.ne_nil_of_mem (center g r s))
    obtain ⟨a,la,ca⟩ := pathCuts plo
    obtain ⟨b,lb,cb⟩ := pathCuts phi
    let sp := s :: (a ++ b)
    have length : sp.length ≤ 2*r+1 := by
      simp only [sp, List.length_cons, List.length_append]
      omega
    let h := within g lo hi sp
    have smaller : Cap h k := by
      apply dropCap cap
      intro cut low high
      by_cases left : s ≤ cut
      · obtain ⟨x,z,e,c,u⟩ := cb cut (.inl ⟨left,high⟩)
        exact ⟨x,z,e,c,by simp [sp,u]⟩
      obtain ⟨x,z,e,c,u⟩ := ca cut (.inr ⟨low,by omega⟩)
      exact ⟨x,z,e,c,by simp [sp,u]⟩
    have subdeg : Degree h d := by
      intro x
      unfold h within
      split
      · exact Nat.le_trans (List.length_filter_le _ _) (deg x)
      · simp
    have branch (x : Int) : ∃ xs : List Int, xs.length ≤ d * bound d r k ∧
        ∀ y, (∃ z ∈ g x, y ∈ ball h r z) → y ∈ xs := by
      obtain ⟨xs,hx,cover⟩ := combine (fun z y => y ∈ ball h r z)
        (bound d r k) (g x) (ih h subdeg smaller)
      refine ⟨xs,Nat.le_trans hx (Nat.mul_le_mul_right _ (deg x)),?_⟩
      rintro y ⟨z,hz,w⟩
      exact cover z hz y w
    obtain ⟨xs,hx,cover⟩ := combine (fun x y => ∃ z ∈ g x, y ∈ ball h r z)
      (d * bound d r k) sp branch
    refine ⟨sp ++ xs, ?_, ?_⟩
    · rw [List.length_append, bound, Nat.mul_add, Nat.mul_one]
      exact Nat.add_le_add length (Nat.le_trans hx (Nat.mul_le_mul_right _ length))
    intro y path
    apply List.mem_append.mpr
    rcases departure sp inside path with hy | ⟨ns,_⟩ | ⟨x,hx,v⟩
    · exact .inl hy
    · exact False.elim (ns List.mem_cons_self)
    · exact .inr (cover x hx y v)

#print axioms pathCuts
#print axioms dropCap
#print axioms departure
#print axioms growth

/- The fixed input bit is part of the finite label. An ordinary step
   returns some label. None stops the walk at the landing cell of an
   advance, or at the cell about to be changed, before that change. -/
structure Frozen where
  labels : List Int
  step : Int → Int → Int × Option Int
  unit : ∀ x q, q ∈ labels → x-1 ≤ (step x q).1 ∧ (step x q).1 ≤ x+1
  valid : ∀ x q z p, q ∈ labels → step x q = (z, some p) → p ∈ labels

inductive Ends (f : Frozen) : Int → Int → Int → Prop
  | finish {x q z} (e : f.step x q = (z,none)) : Ends f x q z
  | go {x q z p y} (e : f.step x q = (z,some p)) (tail : Ends f z p y) :
      Ends f x q y

variable {f : Frozen} {x q z b : Int}

/-- An infinite stall has no endpoint. Any two finite runs from the
    same cell and label stop at the same site. -/
theorem single (first : Ends f x q y) (second : Ends f x q z) : y = z := by
  induction first with
  | finish e =>
    cases second with
    | finish h => rw [e] at h; exact (Prod.mk.inj h).1
    | go h => rw [e] at h; cases h
  | go e _ ih =>
    cases second with
    | finish h => rw [e] at h; cases h
    | go h tail =>
      rw [e] at h
      cases h
      exact ih tail

def jump (f : Frozen) (x y : Int) := ∃ q ∈ f.labels, Ends f x q y

private theorem endsList (f : Frozen) (x : Int) (labels : List Int) :
    ∃ ys : List Int, ys.length ≤ labels.length ∧
      ∀ y, y ∈ ys ↔ ∃ q ∈ labels, Ends f x q y := by
  induction labels with
  | nil => exact ⟨[], by simp, by simp⟩
  | cons q l ih =>
    obtain ⟨ys,hy,cover⟩ := ih
    by_cases terminates : ∃ z, Ends f x q z
    · obtain ⟨z,hz⟩ := terminates
      refine ⟨z::ys, by simpa, ?_⟩
      intro y
      constructor
      · intro mem
        rcases List.mem_cons.mp mem with eq | rest
        · exact ⟨q,List.mem_cons_self,eq ▸ hz⟩
        obtain ⟨p,hp,e⟩ := (cover _).mp rest
        exact ⟨p,List.mem_cons_of_mem _ hp,e⟩
      rintro ⟨p,hp,e⟩
      rcases List.mem_cons.mp hp with eq | rest
      · subst p
        exact List.mem_cons.mpr (.inl (single e hz))
      exact List.mem_cons_of_mem _ ((cover y).mpr ⟨p,rest,e⟩)
    refine ⟨ys, by rw [List.length_cons]; omega, ?_⟩
    intro y
    rw [cover]
    constructor
    · rintro ⟨p,hp,e⟩
      exact ⟨p,List.mem_cons_of_mem _ hp,e⟩
    rintro ⟨p,hp,e⟩
    rcases List.mem_cons.mp hp with eq | rest
    · subst p
      exact False.elim (terminates ⟨y,e⟩)
    exact ⟨p,rest,e⟩

theorem firstCross (path : Ends f x q y) (label : q ∈ f.labels)
    (cross : Cross b x y) :
    y = b ∨ y = b+1 ∨ jump f b y ∨ jump f (b+1) y := by
  induction path with
  | @finish x q z e =>
    have u := f.unit x q label
    rw [e] at u
    simp only at u
    unfold Cross at cross
    omega
  | @go x q z p y e tail ih =>
    have next := f.valid x q z p label e
    by_cases crossed : Cross b x z
    · have u := f.unit x q label
      rw [e] at u
      simp only at u
      unfold Cross at crossed
      have eq : z = b ∨ z = b+1 := by omega
      rcases eq with h | h
      · subst z
        exact Or.inr (Or.inr (Or.inl ⟨p,next,tail⟩))
      subst z
      exact Or.inr (Or.inr (Or.inr ⟨p,next,tail⟩))
    apply ih next
    unfold Cross at *
    omega

/-- Construct the graph even if some stalls do not terminate. -/
theorem collapse (f : Frozen) :
    ∃ g : Graph, (∀ x y, y ∈ g x ↔ jump f x y) ∧
      Degree g f.labels.length ∧ Cap g (2*f.labels.length+2) := by
  let g : Graph := fun x => (endsList f x f.labels).choose
  have deg : Degree g f.labels.length :=
    fun x => (endsList f x f.labels).choose_spec.1
  have exactEdges : ∀ x y, y ∈ g x ↔ jump f x y :=
    fun x => (endsList f x f.labels).choose_spec.2
  refine ⟨g,exactEdges,deg,?_⟩
  intro b
  refine ⟨b::(b+1)::(g b ++ g (b+1)), ?_, ?_⟩
  · have l := deg b
    have r := deg (b+1)
    simp only [List.length_cons, List.length_append]
    omega
  intro x y edge cross
  obtain ⟨q,label,path⟩ := (exactEdges x y).mp edge
  simp only [List.mem_cons, List.mem_append, exactEdges]
  exact firstCross path label cross

#print axioms single
#print axioms firstCross
#print axioms collapse

end EditGrowth

namespace EditGrowth

theorem follow {g : Graph} {x y z : Int} {a b : Nat}
    (l : y ∈ ball g a x) (r : z ∈ ball g b y) : z ∈ ball g (a+b) x := by
  induction a generalizing x with
  | zero =>
    simp only [ball, List.mem_singleton] at l
    simpa [l] using r
  | succ a ih =>
    rw [ball, List.mem_cons, List.mem_flatMap] at l
    rw [Nat.succ_add]
    rcases l with eq | ⟨w,h,t⟩
    · subst y
      exact more (ih (center _ _ _))
    rw [ball, List.mem_cons, List.mem_flatMap]
    exact .inr ⟨w,h,ih t⟩

/- The initial head is an implicit root. Each element gives the
   endpoint of a directed walk from the parent, a walk budget, a
   terminal flag, its children and its subsequent siblings. -/
inductive Forest where
  | nil
  | node (cell : Int) (len : Nat) (terminal : Bool) (children rest : Forest)

namespace Forest

def nodes : Forest → Nat
  | nil => 0
  | node _ _ _ ch rest => 1 + nodes ch + nodes rest

def roots : Forest → Nat
  | nil => 0
  | node _ _ _ _ rest => 1 + roots rest

def weight : Forest → Nat
  | nil => 0
  | node _ a _ ch rest => a + weight ch + weight rest

def keep : Forest → List Int
  | nil => []
  | node y _ k ch rest => (if k then [y] else []) ++ keep ch ++ keep rest

def valid (g : Graph) (x : Int) : Forest → Prop
  | nil => True
  | node y a _ ch rest => y ∈ ball g a x ∧ valid g y ch ∧ valid g x rest

/-- Pruning and contracting preserves every designated cell, does not
    add to total travel in the augmented graph, and leaves at most two
    nodes for each designated site. Walks are only used forwards. -/
theorem prune {g : Graph} {x : Int} (f : Forest) (h : valid g x f) :
    ∃ out : Forest, valid g x out ∧ keep out = keep f ∧
      weight out ≤ weight f ∧ nodes out + roots out ≤ 2 * (keep f).length := by
  induction f generalizing x with
  | nil => exact ⟨nil,h,rfl,Nat.le_refl _,Nat.le_refl _⟩
  | node y a k ch rest ih tail =>
    rw [valid] at h
    obtain ⟨v,hv,kv,wv,nv⟩ := ih h.2.1
    obtain ⟨u,hu,ku,wu,nu⟩ := tail h.2.2
    by_cases enough : k = true ∨ 2 ≤ roots v
    · refine ⟨node y a k v u, ⟨h.1,hv,hu⟩, ?_, ?_, ?_⟩
      · simp only [keep, kv, ku]
      · simp only [weight]
        omega
      · cases k <;> simp [nodes, roots, keep] at enough ⊢ <;> omega
    have no : k = false := by cases k <;> simp_all
    subst k
    cases v with
    | nil =>
      refine ⟨u,hu,?_,?_,?_⟩
      · simp [keep,← kv,ku]
      · simp only [weight]
        omega
      · simp [keep]; omega
    | node z b term kids others =>
      cases others with
      | node => simp [roots] at enough; omega
      | nil =>
        rw [valid] at hv
        refine ⟨node z (a+b) term kids u, ⟨follow h.1 hv.1,hv.2.1,hu⟩, ?_, ?_, ?_⟩
        · simp [keep,← kv,ku]
        · simp only [weight] at wv ⊢
          omega
        · simp only [keep, nodes, roots, List.length_append] at nv ⊢
          omega

#print axioms EditGrowth.follow
#print axioms prune

end Forest
end EditGrowth
