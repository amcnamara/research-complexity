import Std

/- A first move has no retained variable. With r+2 rounds the first
   needs a vertex outside radius r+1, later moves only need room
   outside radius r. Each side has its own labelled carrier. -/
namespace RootedLift

structure Graph (V : Type) where
  root : V
  adj : V → V → Prop
  sym : ∀ {x y}, adj x y → adj y x
  ir : ∀ x, ¬ adj x x

variable {A B : Type} {r i : Nat}

namespace Graph
variable (G : Graph A)

def live (x : A) := ∃ y, G.adj x y
def near : Nat → A → Prop
  | 0 => fun x => x = G.root
  | t+1 => fun x => near t x ∨ ∃ y, G.adj x y ∧ near t y

theorem mono {i j} (h : i ≤ j) {x} (p : G.near i x) : G.near j x := by
  induction h with
  | refl => exact p
  | step _ ih => exact Or.inl ih

theorem apart {x y} (out : ¬G.near (i+1) x) (inn : G.near i y) :
    x ≠ y ∧ ¬G.adj x y :=
  ⟨fun eq => out (Or.inl (eq.symm ▸ inn)), fun e => out (Or.inr ⟨y,e,inn⟩)⟩

structure Space (r : Nat) : Prop where
  initial : ∃ y, G.live y ∧ ¬G.near (r+1) y
  reply : ∀ x, ∃ y, G.live y ∧ ¬G.near r y ∧ x ≠ y ∧ ¬G.adj x y

end Graph

variable {G : Graph A} {H : Graph B}

/-- Common root component and matching of all isolates can be supplied
    by a partial correspondence, with no bound on the rest. -/
structure View (G : Graph A) (H : Graph B) (r : Nat) where
  same : A → B → Prop
  left : ∀ x, G.near (r+2) x ∨ ¬G.live x → ∃ y, same x y
  right : ∀ y, H.near (r+2) y ∨ ¬H.live y → ∃ x, same x y
  layer : ∀ {x y i}, same x y → (G.near i x ↔ H.near i y)
  live : ∀ {x y}, same x y → (G.live x ↔ H.live y)
  pair : ∀ {x y u v}, same x y → same u v →
    (x = u ↔ y = v) ∧ (G.adj x u ↔ H.adj y v)
  a : G.Space r
  b : H.Space r

namespace View
variable (V : View G H r)

def flip : View H G r where
  same y x := V.same x y
  left := V.right
  right := V.left
  layer h := (V.layer h).symm
  live h := (V.live h).symm
  pair h k := ⟨(V.pair h k).1.symm, (V.pair h k).2.symm⟩
  a := V.b
  b := V.a

def link (i : Nat) (x : A) (y : B) :=
  V.same x y ∨ (G.live x ∧ H.live y ∧ ¬G.near i x ∧ ¬H.near i y)

theorem swap {x y} : V.link i x y ↔ V.flip.link i y x := by
  unfold link
  change V.same x y ∨ _ ↔ V.same x y ∨ _
  simp only [and_comm, and_left_comm, and_assoc]

theorem initial (x : A) : ∃ y, V.link (r+1) x y := by
  by_cases p : G.near (r+1) x ∨ ¬G.live x
  · obtain ⟨y,h⟩ := V.left x (p.imp_left (G.mono (by omega)))
    exact ⟨y,Or.inl h⟩
  obtain ⟨y,h,out⟩ := V.b.initial
  have live : G.live x := Classical.byContradiction (fun bad => p (Or.inr bad))
  exact ⟨y,Or.inr ⟨live,h,fun z => p (Or.inl z),out⟩⟩

theorem relax {x y} (h : V.link (i+1) x y) : V.link i x y := by
  rcases h with c|⟨a,b,p,q⟩
  · exact Or.inl c
  exact Or.inr ⟨a,b,fun u => p (Or.inl u),fun u => q (Or.inl u)⟩

theorem flag {x y} (h : V.link i x y) : x = G.root ↔ y = H.root := by
  rcases h with c|⟨_,_,p,q⟩
  · exact V.layer (i:=0) c
  exact iff_of_false (fun u => p (G.mono (Nat.zero_le _) u))
    (fun u => q (H.mono (Nat.zero_le _) u))

theorem step {x y} (le : i ≤ r) (h : V.link (i+1) x y) (z : A) :
    ∃ w, V.link i z w ∧ (x = z ↔ y = w) ∧ (G.adj x z ↔ H.adj y w) := by
  by_cases eq : x = z
  · subst z
    exact ⟨y,V.relax h,iff_of_true rfl rfl,iff_of_false (G.ir _) (H.ir _)⟩
  by_cases close : G.near i z ∨ ¬G.live z
  · obtain ⟨w,m⟩ := V.left z (close.imp_left (G.mono (by omega)))
    refine ⟨w,Or.inl m,?_⟩
    rcases h with c|⟨a,b,p,q⟩
    · exact V.pair c m
    rcases close with inn|iso
    · obtain ⟨d,e⟩ := G.apart p inn
      obtain ⟨f,g⟩ := H.apart q ((V.layer m).mp inn)
      exact ⟨iff_of_false d f,iff_of_false e g⟩
    · have iso' : ¬H.live w := fun k => iso ((V.live m).mpr k)
      exact ⟨iff_of_false eq (fun f => iso' (f ▸ b)),
        iff_of_false (fun e => iso ⟨x,G.sym e⟩) (fun e => iso' ⟨y,H.sym e⟩)⟩
  have a : G.live z := Classical.byContradiction (fun bad => close (Or.inr bad))
  have out : ¬G.near i z := fun k => close (Or.inl k)
  by_cases edge : G.adj x z
  · by_cases near : G.near (i+1) x
    · have sm : V.same x y := h.elim id (fun k => (k.2.2.1 near).elim)
      have localz : G.near (r+2) z :=
        G.mono (by omega : i+2 ≤ r+2) (Or.inr ⟨x,G.sym edge,near⟩)
      obtain ⟨w,m⟩ := V.left z (Or.inl localz)
      exact ⟨w,Or.inl m,V.pair sm m⟩
    have live : H.live y := h.elim (fun k => (V.live k).mp ⟨z,edge⟩) (fun k => k.2.1)
    have far : ¬H.near (i+1) y :=
      h.elim (fun k u => near ((V.layer k).mpr u)) (fun k => k.2.2.2)
    obtain ⟨w,e⟩ := live
    have d : y ≠ w := fun f => H.ir w (f ▸ e)
    exact ⟨w,Or.inr ⟨a,⟨y,H.sym e⟩,out,fun k => far (Or.inr ⟨w,e,k⟩)⟩,
      iff_of_false eq d,iff_of_true edge e⟩
  obtain ⟨w,b,p,d,f⟩ := V.b.reply y
  exact ⟨w,Or.inr ⟨a,b,out,fun k => p (H.mono le k)⟩,iff_of_false eq d,iff_of_false edge f⟩
end View

/-- Successive unary refinements using equality, adjacency and their
    complementary case. The first quantified name has no partner. -/
def matched (G : Graph A) (H : Graph B) : Nat → A → B → Prop
  | 0, x, y => (x = G.root ↔ y = H.root)
  | j+1, x, y =>
    matched G H j x y ∧
    (∀ z, ∃ w, matched G H j z w ∧ (x = z ↔ y = w) ∧ (G.adj x z ↔ H.adj y w)) ∧
    (∀ w, ∃ z, matched G H j z w ∧ (x = z ↔ y = w) ∧ (G.adj x z ↔ H.adj y w))

theorem refineAll (V : View G H r) (le : i ≤ r+1) {x y} (lk : V.link i x y) :
    matched G H i x y := by
  induction i generalizing x y with
  | zero => exact V.flag lk
  | succ i ih =>
    have b : i ≤ r := by omega
    have b' : i ≤ r+1 := by omega
    refine ⟨ih b' (V.relax lk),?_,?_⟩
    · intro z
      obtain ⟨w,m,e,a⟩ := V.step b lk z
      exact ⟨w,ih b' m,e,a⟩
    · intro w
      obtain ⟨z,m,e,a⟩ := V.flip.step b ((V.swap).mp lk) w
      exact ⟨z,ih b' ((V.swap).mpr m),e.symm,a.symm⟩

theorem firstMoves (V : View G H r) :
    (∀ x, ∃ y, matched G H (r+1) x y) ∧ (∀ y, ∃ x, matched G H (r+1) x y) := by
  constructor
  · intro x
    obtain ⟨y,h⟩ := V.initial x
    exact ⟨y,refineAll V (Nat.le_refl _) h⟩
  · intro y
    obtain ⟨x,h⟩ := V.flip.initial y
    exact ⟨x,refineAll V (Nat.le_refl _) ((V.swap).mpr h)⟩

#print axioms View.step
#print axioms firstMoves
end RootedLift
